package mc.camera;

import com.google.gson.*;
import net.minecraft.client.MinecraftClient;
import java.nio.file.*;

public final class EconomyDiagnostics {
    static String previous="";
    static void write(EconomyScreen s,boolean open) {
        var w=MinecraftClient.getInstance().getWindow();var j=new JsonObject();
        j.addProperty("open",open);j.addProperty("left",s.left);j.addProperty("top",s.top);
        j.addProperty("screen_width",w.getScaledWidth());j.addProperty("screen_height",w.getScaledHeight());
        j.addProperty("window_width",w.getWidth());j.addProperty("window_height",w.getHeight());
        j.addProperty("actor_uuid",s.actor);j.addProperty("busy",s.actions.busy());
        j.addProperty("amount",s.amount==null?"":s.amount.getText());j.add("station",s.station);
        j.add("episode_id",InputChannel.state.get("episode_id"));j.add("tick",InputChannel.state.get("tick"));
        String text=j.toString();if(previous.equals(text))return;previous=text;
        try {
            Path file=InputChannel.folder.resolve("economy-view.json"),part=InputChannel.folder.resolve("economy-view.part");
            Files.writeString(part,text);Files.move(part,file,StandardCopyOption.REPLACE_EXISTING);
        }catch(Exception e){System.err.println("ECONOMY_DIAGNOSTIC_FAILED "+e);}
    }
}
