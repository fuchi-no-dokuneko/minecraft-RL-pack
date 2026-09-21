package mc.camera;

import com.google.gson.*;
import net.minecraft.client.MinecraftClient;
import net.minecraft.client.gui.DrawContext;
import net.minecraft.text.Text;
import net.minecraft.util.Identifier;

public final class TradeDrawing {
    static int page;
    static JsonObject data(JsonObject view) {
        return view==null||!view.has("merchant")||view.get("merchant").isJsonNull()?null:view.getAsJsonObject("merchant");
    }
    static void item(DrawContext d,JsonObject row,String key,int x,int y) {
        if(!row.has(key)||row.get(key).isJsonNull())return;
        var stack=InventoryDrawing.decode(row.getAsJsonObject(key));d.drawItem(stack,x,y);
        d.drawItemInSlot(MinecraftClient.getInstance().textRenderer,stack,x,y);
    }
    public static void draw(DrawContext d,JsonObject view,int x,int y,int mx,int my) {
        var v=data(view);if(v==null)return;var offers=v.getAsJsonArray("offers");
        int pages=Math.max(1,(offers.size()+6)/7);page=Math.min(page,pages-1);
        var font=MinecraftClient.getInstance().textRenderer;
        d.drawTexture(Identifier.ofVanilla("textures/gui/container/villager.png"),x,y,0,0,276,166,512,256);
        d.drawText(font,"< Trades "+(page+1)+"/"+pages+" >",x+5,y+5,0x303030,false);
        d.drawText(font,"Level "+v.get("level")+" | XP "+v.get("experience"),x+113,y+7,0x303030,false);
        for(int i=0;i<7&&page*7+i<offers.size();i++) {
            var row=offers.get(page*7+i).getAsJsonObject();int top=y+17+i*20;
            boolean hover=mx>=x+5&&mx<x+95&&my>=top&&my<top+20;
            d.fill(x+5,top,x+95,top+19,row.get("disabled").getAsBoolean()?0xff888888:hover?0xffeeeeee:0xffb0b0b0);
            item(d,row,"buy",x+8,top+1);item(d,row,"buy_second",x+31,top+1);
            d.drawText(font,">",x+53,top+5,0x303030,false);item(d,row,"sell",x+71,top+1);
            if(hover)d.drawTooltip(font,Text.literal("Uses "+row.get("uses")+" / "+row.get("max_uses")),mx,my);
        }
    }
    static boolean click(double x,double y,int button,JsonObject view,InventoryActions actions) {
        var v=data(view);if(v==null||button!=0||x<5||x>=95)return false;
        if(y>=3&&y<16){page=Math.max(0,page+(x<50?-1:1));return true;}
        int index=page*7+(int)(y-17)/20;
        if(y<17||y>=157||index>=v.getAsJsonArray("offers").size())return false;
        var op=ControlAim.player("select_trade");var args=op.getAsJsonObject("args");
        args.add("sync_id",view.get("sync_id"));args.addProperty("trade_index",index);actions.queue(op);return true;
    }
}
