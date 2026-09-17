package mc.camera;

import com.google.gson.JsonArray;
import net.minecraft.client.MinecraftClient;
import net.minecraft.client.gui.DrawContext;
import net.minecraft.text.Text;
import java.util.*;

public final class RecipeGrid {
    public static void draw(DrawContext d,JsonArray recipes,int page,int left,int top,int mouseX,int mouseY) {
        var text=MinecraftClient.getInstance().textRenderer;
        for(int i=0;i<25&&page*25+i<recipes.size();i++) {
            var r=recipes.get(page*25+i).getAsJsonObject();int sx=left+8+(i%5)*24,sy=top+72+(i/5)*24;
            d.fill(sx-2,sy-2,sx+19,sy+19,r.get("craftable").getAsBoolean()?0xff619354:0xff858585);
            var item=InventoryDrawing.decode(r.getAsJsonObject("stack"));d.drawItem(item,sx,sy);d.drawItemInSlot(text,item,sx,sy);
            if(mouseX>=sx-2&&mouseX<sx+19&&mouseY>=sy-2&&mouseY<sy+19)
                d.drawTooltip(text,List.of(item.getName(),Text.literal(r.get("recipe_id").getAsString()),
                    Text.literal(r.get("craftable").getAsBoolean()?"Click: fill | Shift: fill all":"Missing ingredients")),Optional.empty(),mouseX,mouseY);
        }
        if(recipes.isEmpty())d.drawText(text,"No matching recipes",left+8,top+90,0x303030,false);
    }
}
