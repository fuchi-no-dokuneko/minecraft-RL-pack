package mc.camera;

import com.google.gson.*;
import net.minecraft.client.MinecraftClient;
import net.minecraft.client.gui.DrawContext;
import net.minecraft.text.Text;
import java.util.*;

public final class RecipePanel {
    JsonArray recipes=new JsonArray();
    int page,left,top;
    static final int PAGE=25;
    public void draw(DrawContext d,JsonObject view,int x,int y,int mouseX,int mouseY) {
        recipes=view.has("recipes")?view.getAsJsonArray("recipes"):new JsonArray();
        page=Math.min(page,Math.max(0,(recipes.size()-1)/PAGE));left=x-148;top=y;
        var text=MinecraftClient.getInstance().textRenderer;
        d.fill(left,top-6,left+136,top+166,0xffc6c6c6);
        d.drawText(text,"Actor recipes",left+8,top+2,0x303030,false);
        for(int i=0;i<PAGE&&page*PAGE+i<recipes.size();i++) {
            var r=recipes.get(page*PAGE+i).getAsJsonObject();int sx=left+8+(i%5)*24,sy=top+18+(i/5)*24;
            d.fill(sx-2,sy-2,sx+19,sy+19,r.get("craftable").getAsBoolean()?0xff619354:0xff858585);
            var item=InventoryDrawing.decode(r.getAsJsonObject("stack"));d.drawItem(item,sx,sy);d.drawItemInSlot(text,item,sx,sy);
            if(mouseX>=sx-2&&mouseX<sx+19&&mouseY>=sy-2&&mouseY<sy+19)
                d.drawTooltip(text,List.of(item.getName(),Text.literal(r.get("recipe_id").getAsString()),
                    Text.literal(r.get("craftable").getAsBoolean()?"Click: fill | Shift: fill all":"Missing ingredients")),Optional.empty(),mouseX,mouseY);
        }
        if(recipes.isEmpty())d.drawText(text,"No unlocked recipes",left+8,top+30,0x303030,false);
        d.drawText(text,"<",left+8,top+148,0x303030,false);d.drawText(text,">",left+116,top+148,0x303030,false);
        d.drawCenteredTextWithShadow(text,(page+1)+" / "+Math.max(1,(recipes.size()+24)/25),left+68,top+148,0xffffff);
    }
    public boolean click(double x,double y,boolean all,JsonObject view,InventoryActions actions) {
        if(x<left||x>=left+136||y<top||y>=top+166)return false;
        if(y>=top+142){page=Math.max(0,Math.min(Math.max(0,(recipes.size()-1)/PAGE),page+(x<left+68?-1:1)));return true;}
        int col=(int)(x-left-6)/24,row=(int)(y-top-16)/24,index=page*PAGE+row*5+col;
        if(x<left+6||y<top+16||col>=5||row>=5||index>=recipes.size())return true;
        var r=recipes.get(index).getAsJsonObject();if(!r.get("craftable").getAsBoolean())return true;
        var op=ControlAim.player("fill_recipe");var args=op.getAsJsonObject("args");
        args.add("sync_id",view.get("sync_id"));args.add("recipe_id",r.get("recipe_id"));args.addProperty("craft_all",all);actions.queue(op);return true;
    }
}
