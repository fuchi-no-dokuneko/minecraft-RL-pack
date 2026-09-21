package mc.camera;

import com.google.gson.*;
import com.mojang.serialization.JsonOps;
import net.minecraft.client.MinecraftClient;
import net.minecraft.client.gui.DrawContext;
import net.minecraft.item.ItemStack;
import java.util.*;

public final class InventoryDrawing {
    record Slot(int id,int x,int y,ItemStack item) {}
    List<Slot> slots=List.of();
    ItemStack cursor=ItemStack.EMPTY;
    int width=176,height=166;
    JsonObject previous;
    public void update(JsonObject view) {
        if(view.equals(previous))return;previous=view.deepCopy();
        var items=new HashMap<Integer,ItemStack>();
        for(var e:view.getAsJsonArray("slots")) {
            var value=e.getAsJsonObject();items.put(value.get("slot").getAsInt(),decode(value.getAsJsonObject("stack")));
        }
        slots=new ArrayList<>();width=176;height=166;
        for(var e:view.getAsJsonArray("layout")) {
            var p=e.getAsJsonObject();int id=p.get("slot").getAsInt(),x=p.get("x").getAsInt(),y=p.get("y").getAsInt();
            slots.add(new Slot(id,x,y,items.getOrDefault(id,ItemStack.EMPTY)));width=Math.max(width,x+24);height=Math.max(height,y+28);
        }
        cursor=!view.has("cursor")||view.get("cursor").isJsonNull()?ItemStack.EMPTY:decode(view.getAsJsonObject("cursor"));
    }
    static ItemStack decode(JsonObject value) {
        var json=value.deepCopy();json.add("id",json.remove("item_id"));
        return ItemStack.CODEC.parse(MinecraftClient.getInstance().world.getRegistryManager().getOps(JsonOps.INSTANCE),json).result().orElse(ItemStack.EMPTY);
    }
    public Slot at(double x,double y) {
        return slots.stream().filter(s->x>=s.x&&x<s.x+16&&y>=s.y&&y<s.y+16).findFirst().orElse(null);
    }
    public void draw(DrawContext d,int left,int top,int mouseX,int mouseY) {
        var text=MinecraftClient.getInstance().textRenderer;
        d.fill(left-8,top-6,left+width+8,top+height,0xffc6c6c6);
        ContainerDrawing.draw(d,previous,left,top,mouseX,mouseY);
        for(var s:slots) {
            int x=left+s.x,y=top+s.y;d.fill(x-1,y-1,x+17,y+17,0xff373737);d.fill(x,y,x+16,y+16,0xff8b8b8b);
            if(!s.item.isEmpty()){d.drawItem(s.item,x,y);d.drawItemInSlot(text,s.item,x,y);}
        }
        var hovered=at(mouseX-left,mouseY-top);
        if(cursor.isEmpty()&&hovered!=null&&!hovered.item.isEmpty())d.drawItemTooltip(text,hovered.item,mouseX,mouseY);
        if(!cursor.isEmpty()){d.drawItem(cursor,mouseX-8,mouseY-8);d.drawItemInSlot(text,cursor,mouseX-8,mouseY-8);}
    }
    public void heading(DrawContext d,net.minecraft.text.Text title,int width,int top,boolean busy) {
        var font=MinecraftClient.getInstance().textRenderer;
        d.drawCenteredTextWithShadow(font,title,width/2,top-22,0xffffff);
        String hint=busy?"Queued | F7 step":"Click: move/split | Shift: quick move | Esc: close";
        d.drawCenteredTextWithShadow(font,hint,width/2,top+Math.max(height,220)+6,0xffffff);
    }

}
