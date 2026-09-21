package mc.camera;

import com.google.gson.JsonObject;
import net.minecraft.client.MinecraftClient;
import net.minecraft.client.gui.DrawContext;
import net.minecraft.text.Text;
import net.minecraft.util.Identifier;

public final class BrewingDrawing {
    static final int[] BUBBLES={29,24,20,16,11,6,0};
    public static JsonObject data(JsonObject view) {
        return view==null||!view.has("brewing")||view.get("brewing").isJsonNull()?null:view.getAsJsonObject("brewing");
    }
    static Identifier sprite(String name){return Identifier.ofVanilla("container/brewing_stand/"+name);}
    public static void draw(DrawContext d,JsonObject view,int x,int y) {
        var b=data(view);if(b==null)return;
        d.drawTexture(Identifier.ofVanilla("textures/gui/container/brewing_stand.png"),x,y,0,0,176,166);
        int fuel=Math.clamp((18*b.get("fuel").getAsInt()+19)/20,0,18);
        if(fuel>0)d.drawGuiTexture(sprite("fuel_length"),18,4,0,0,x+60,y+44,fuel,4);
        int ticks=b.get("brew_ticks").getAsInt();
        if(ticks>0) {
            int progress=(int)(28*(1-ticks/400f));
            if(progress>0)d.drawGuiTexture(sprite("brew_progress"),9,28,0,0,x+97,y+16,9,progress);
            int bubbles=BUBBLES[ticks/2%7];
            if(bubbles>0)d.drawGuiTexture(sprite("bubbles"),12,29,0,29-bubbles,x+63,y+43-bubbles,12,bubbles);
        }
        var text=MinecraftClient.getInstance().textRenderer;
        d.drawText(text,Text.translatable("container.brewing"),x+8,y+6,0x404040,false);
        d.drawText(text,Text.translatable("container.inventory"),x+8,y+72,0x404040,false);
    }
}
