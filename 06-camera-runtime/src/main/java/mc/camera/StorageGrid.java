package mc.camera;

import com.google.gson.*;
import net.minecraft.client.MinecraftClient;
import net.minecraft.client.gui.DrawContext;
import java.util.*;

public final class StorageGrid {
    record Slot(int id,int x,int y,JsonObject stack) {}
    final List<Slot> slots=new ArrayList<>();
    public void update(JsonObject actor,StorageData data) {
        slots.clear();var stock=data.ready()?data.page.getAsJsonArray("items"):new JsonArray();
        for(int i=0;i<45;i++)slots.add(new Slot(i,16+i%9*24,30+i/9*24,i<stock.size()?stock.get(i).getAsJsonObject():null));
        var inventory=new HashMap<Integer,JsonObject>();
        for(var e:actor.getAsJsonArray("inventory")) {
            var s=e.getAsJsonObject();inventory.put(s.get("slot").getAsInt(),s.getAsJsonObject("stack"));
        }
        for(int i=0;i<36;i++)slots.add(new Slot(100+i,264+i%9*24,30+i/9*24,inventory.get(i)));
    }
    public Slot at(double x,double y){return slots.stream().filter(s->x>=s.x&&x<s.x+20&&y>=s.y&&y<s.y+20).findFirst().orElse(null);}
    public void draw(DrawContext d,int left,int top,int mouseX,int mouseY) {
        var text=MinecraftClient.getInstance().textRenderer;
        for(var s:slots) {
            int x=left+s.x,y=top+s.y;d.fill(x-1,y-1,x+21,y+21,0xff383838);d.fill(x,y,x+20,y+20,0xff858585);
            if(s.stack==null)continue;
            var one=s.stack.deepCopy();one.addProperty("count",1);var item=InventoryDrawing.decode(one);
            d.drawItem(item,x+2,y+1);int count=s.stack.get("count").getAsInt();String label=count>999?"999+":""+count;
            d.drawTextWithShadow(text,label,x+20-text.getWidth(label),y+13,0xffffff);
        }
        var s=at(mouseX-left,mouseY-top);
        if(s!=null&&s.stack!=null) {
            var one=s.stack.deepCopy();one.addProperty("count",1);
            d.drawItemTooltip(text,InventoryDrawing.decode(one),mouseX,mouseY);
            d.drawTextWithShadow(text,"Quantity: "+s.stack.get("count"),left+264,top+151,0xffffff);
        }
    }
    public JsonObject operation(Slot slot,String actor,boolean stack) {
        var item=slot.stack.deepCopy();var one=item.deepCopy();one.addProperty("count",1);
        int count=stack?Math.min(item.get("count").getAsInt(),InventoryDrawing.decode(one).getMaxCount()):1;
        item.addProperty("count",count);var args=new JsonObject();args.addProperty("operation",slot.id<100?"withdraw":"deposit");
        args.addProperty("human_r_uuid",actor);args.add("item",item);return ControlAim.operation("storage",args);
    }
}
