package mc.camera;

import com.google.gson.*;
import net.minecraft.client.MinecraftClient;
import net.minecraft.client.gui.DrawContext;
import net.minecraft.text.Text;
import net.minecraft.util.Identifier;

public final class EnchantDrawing {
    static JsonObject data(JsonObject view) {
        return view==null||!view.has("enchanting")||view.get("enchanting").isJsonNull()?null:view.getAsJsonObject("enchanting");
    }
    static Text label(JsonObject row) {
        if(!row.has("enchantment_id")||row.get("enchantment_id").isJsonNull())return Text.literal("Unavailable");
        String id=row.get("enchantment_id").getAsString().replace(':','.');
        return Text.translatable("enchantment."+id).append(" "+row.get("enchantment_level").getAsInt());
    }
    public static void draw(DrawContext d,JsonObject view,int x,int y,int mx,int my) {
        var v=data(view);if(v==null)return;var font=MinecraftClient.getInstance().textRenderer;
        d.drawTexture(Identifier.ofVanilla("textures/gui/container/enchanting_table.png"),x,y,0,0,176,166);
        d.drawText(font,"XP "+v.get("player_level").getAsInt(),x+8,y+7,0x305520,false);
        for(var item:v.getAsJsonArray("options")) {
            var row=item.getAsJsonObject();int i=row.get("button").getAsInt(),top=y+14+i*19;
            boolean enabled=row.get("available").getAsBoolean(),hover=mx>=x+60&&mx<x+168&&my>=top&&my<top+19;
            String suffix=!enabled?"_disabled":hover?"_highlighted":"";
            d.drawGuiTexture(Identifier.ofVanilla("container/enchanting_table/enchantment_slot"+suffix),x+60,top,108,19);
            d.drawText(font,font.trimToWidth(label(row).getString(),76),x+64,top+5,enabled?0x80ff20:0xaaaaaa,false);
            String cost=row.get("required_level").getAsString();
            d.drawText(font,cost,x+165-font.getWidth(cost),top+5,0xffffff,false);
            if(hover)d.drawTooltip(font,EnchantHints.read(row),mx,my);
        }
    }
    public static boolean click(double x,double y,int button,JsonObject view,InventoryActions actions) {
        var v=data(view);if(v==null||button!=0||x<60||x>=168||y<14||y>=71)return false;
        int index=(int)(y-14)/19;
        if(v.getAsJsonArray("options").get(index).getAsJsonObject().get("available").getAsBoolean()) {
            var op=ControlAim.player("screen_button");var args=op.getAsJsonObject("args");
            args.add("sync_id",view.get("sync_id"));args.addProperty("button",index);actions.queue(op);
        }
        return true;
    }
}
