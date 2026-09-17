package mc.camera;

import com.google.gson.*;
import net.minecraft.client.MinecraftClient;
import java.nio.file.*;

public final class StorageDiagnostics {
    static String previous="";
    public static void write(StorageScreen s,boolean open) {
        var w=MinecraftClient.getInstance().getWindow();var j=new JsonObject();
        j.addProperty("open",open);j.addProperty("left",s.left);j.addProperty("top",s.top);
        j.addProperty("screen_width",w.getScaledWidth());j.addProperty("screen_height",w.getScaledHeight());
        j.addProperty("window_width",w.getWidth());j.addProperty("window_height",w.getHeight());
        j.addProperty("actor_uuid",s.actor);j.addProperty("busy",s.actions.busy());j.addProperty("ready",s.data.ready());
        j.add("page",s.data.page);var slots=new JsonArray();
        for(var slot:s.grid.slots) {
            var p=new JsonObject();p.addProperty("slot",slot.id());p.addProperty("x",slot.x());p.addProperty("y",slot.y());
            p.add("stack",slot.stack());slots.add(p);
        }
        j.add("slots",slots);String text=j.toString();if(previous.equals(text))return;previous=text;
        try {
            Path file=InputChannel.folder.resolve("storage-view.json"),part=InputChannel.folder.resolve("storage-view.part");
            Files.writeString(part,text);Files.move(part,file,StandardCopyOption.REPLACE_EXISTING);
        }catch(Exception e){System.err.println("STORAGE_DIAGNOSTIC_FAILED "+e);}
    }
}
