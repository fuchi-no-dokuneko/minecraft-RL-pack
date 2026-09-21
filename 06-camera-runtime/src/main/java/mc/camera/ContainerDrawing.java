package mc.camera;

import com.google.gson.JsonObject;
import net.minecraft.client.gui.DrawContext;

public final class ContainerDrawing {
    public static void draw(DrawContext d,JsonObject view,int x,int y,int mouseX,int mouseY) {
        FurnaceDrawing.draw(d,view,x,y);
        BrewingDrawing.draw(d,view,x,y);
        EnchantDrawing.draw(d,view,x,y,mouseX,mouseY);
    }
}
