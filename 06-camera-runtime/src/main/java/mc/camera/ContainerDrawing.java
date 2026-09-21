package mc.camera;

import com.google.gson.JsonObject;
import net.minecraft.client.gui.DrawContext;

public final class ContainerDrawing {
    public static void draw(DrawContext d,JsonObject view,int x,int y,int mouseX,int mouseY) {
        FurnaceDrawing.draw(d,view,x,y);
        BrewingDrawing.draw(d,view,x,y);
        EnchantDrawing.draw(d,view,x,y,mouseX,mouseY);
        TradeDrawing.draw(d,view,x,y,mouseX,mouseY);
    }
    public static boolean special(JsonObject view) {
        return EnchantDrawing.data(view)!=null||BrewingDrawing.data(view)!=null||TradeDrawing.data(view)!=null;
    }
    public static boolean click(double x,double y,int button,JsonObject view,InventoryActions actions) {
        return EnchantDrawing.click(x,y,button,view,actions)||TradeDrawing.click(x,y,button,view,actions);
    }
}
