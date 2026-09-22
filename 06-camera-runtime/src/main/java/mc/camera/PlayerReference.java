package mc.camera;

import com.google.gson.*;
import java.nio.file.*;
import net.fabricmc.fabric.api.client.event.lifecycle.v1.ClientTickEvents;
import net.minecraft.client.MinecraftClient;

public final class PlayerReference {
    public static boolean running,frame;
    static String last="";
    static int tick;
    static JsonObject command;
    static JsonArray rows;
    static final Path data=Path.of(System.getProperty("camera.data"));
    public static void install() {
        ClientTickEvents.START_CLIENT_TICK.register(PlayerReference::start);
        ClientTickEvents.END_CLIENT_TICK.register(PlayerReference::end);
        ClientTickEvents.END_CLIENT_TICK.register(DisplaySetup::tick);
        ClientTickEvents.END_CLIENT_TICK.register(Reconnect::tick);
    }
    static void start(MinecraftClient c) {
        frame=false;if(c.player==null||c.world==null||c.currentScreen!=null)return;
        try {
            var file=data.resolve("command.json");if(!Files.exists(file))return;
            var next=JsonParser.parseString(Files.readString(file)).getAsJsonObject();
            if(!running&&!next.get("id").getAsString().equals(last)) {
                if(!ReferenceMotion.ready(c,next))return;
                command=next;last=next.get("id").getAsString();tick=0;rows=new JsonArray();
                ReferenceMotion.reset(c,next);running=true;
            }
            if(running)ReferenceMotion.input(c,command);
        } catch(Exception e){throw new IllegalStateException("PLAYER_REFERENCE_INPUT",e);}
    }
    static void end(MinecraftClient c) {
        if(!frame||c.player==null)return;
        rows.add(ReferenceMotion.state(c.player));
        if(++tick<command.get("ticks").getAsInt())return;
        running=false;net.minecraft.client.option.KeyBinding.unpressAll();
        var result=new JsonObject();result.addProperty("id",last);result.add("rows",rows);
        try {
            var temp=data.resolve("result.tmp");Files.writeString(temp,result.toString());
            Files.move(temp,data.resolve("result.json"),StandardCopyOption.REPLACE_EXISTING,StandardCopyOption.ATOMIC_MOVE);
        } catch(Exception e){throw new IllegalStateException("PLAYER_REFERENCE_OUTPUT",e);}
    }
}
