package mc.camera;

import com.google.gson.JsonObject;
import net.minecraft.client.MinecraftClient;
import net.minecraft.client.gui.DrawContext;
import net.minecraft.text.Text;
import net.minecraft.util.Identifier;

public final class FurnaceDrawing {
    public static void draw(DrawContext d,JsonObject view,int x,int y) {
        if(view==null||!view.has("furnace")||view.get("furnace").isJsonNull())return;
        String type=view.get("type").getAsString().substring("minecraft:".length());
        var f=view.getAsJsonObject("furnace");
        d.drawTexture(Identifier.ofVanilla("textures/gui/container/"+type+".png"),x,y,0,0,176,166);
        if(f.get("burning").getAsBoolean()) {
            int h=(int)Math.ceil(f.get("fuel_progress").getAsFloat()*13)+1;
            d.drawGuiTexture(Identifier.ofVanilla("container/"+type+"/lit_progress"),14,14,0,14-h,x+56,y+50-h,14,h);
        }
        int w=(int)Math.ceil(f.get("cook_progress").getAsFloat()*24);
        if(w>0)d.drawGuiTexture(Identifier.ofVanilla("container/"+type+"/burn_progress"),24,16,0,0,x+79,y+34,w,16);
        var text=MinecraftClient.getInstance().textRenderer;
        d.drawText(text,Text.translatable("container."+type),x+8,y+6,0x404040,false);
        d.drawText(text,Text.translatable("container.inventory"),x+8,y+72,0x404040,false);
    }
}
