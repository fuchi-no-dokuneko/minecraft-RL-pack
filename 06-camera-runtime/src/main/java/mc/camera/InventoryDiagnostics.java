package mc.camera;

import com.google.gson.JsonObject;
import java.nio.file.*;
import net.minecraft.client.MinecraftClient;

public final class InventoryDiagnostics {
    static String previous="";
    public static void write(boolean open,int left,int top,JsonObject view) {
        var c=MinecraftClient.getInstance();var value=new JsonObject();
        value.addProperty("open",open);value.addProperty("left",left);value.addProperty("top",top);
        value.addProperty("screen_width",c.getWindow().getScaledWidth());
        value.addProperty("screen_height",c.getWindow().getScaledHeight());
        value.addProperty("window_width",c.getWindow().getWidth());
        value.addProperty("window_height",c.getWindow().getHeight());
        if(open)value.add("recipe_panel",RecipePanel.state);
        value.add("view",view);String text=value.toString();if(text.equals(previous))return;previous=text;
        try {
            Path file=InputChannel.folder.resolve("inventory-view.json"),part=InputChannel.folder.resolve("inventory-view.part");
            Files.writeString(part,text);Files.move(part,file,StandardCopyOption.REPLACE_EXISTING);
        }catch(Exception e){System.err.println("INVENTORY_DIAGNOSTIC_FAILED "+e);}
    }
}
