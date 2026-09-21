package mc.camera;

import com.google.gson.*;
import net.minecraft.client.MinecraftClient;
import net.minecraft.client.gui.DrawContext;

public final class EconomyDrawing {
    static int amount(EconomyScreen s){try{return Integer.parseInt(s.amount.getText());}catch(Exception e){return 0;}}
    static void queue(EconomyScreen s) {
        if(s.actions.busy()||!s.birth()&&amount(s)<1)return;
        var args=new JsonObject();args.add("block_pos",s.station.get("block_pos"));
        if(!s.birth())args.addProperty("soul_amount",amount(s));
        s.actions.queue(ControlAim.operation(s.birth()?"reproduce":"purchase",args));
    }
    static void text(EconomyScreen s,DrawContext d,String value,int y,int color) {
        d.drawTextWithShadow(MinecraftClient.getInstance().textRenderer,value,s.left+20,s.top+y,color);
    }
    static void draw(EconomyScreen s,DrawContext d) {
        var a=InputChannel.actor();if(a==null)return;
        d.fill(s.left,s.top,s.left+360,s.top+230,0xf0282b30);
        text(s,d,s.getTitle().getString(),16,0xffffff);
        text(s,d,"Balance: "+a.getAsJsonObject("skills").get("soul_balance")+" soul stones",40,0x88ffbb);
        if(s.birth()) {
            text(s,d,"Cost: "+s.station.get("cost")+" | Birth: "+s.station.get("actor_kind").getAsString(),70,0xffffff);
            text(s,d,"One new person with independent belongings",94,0xffffff);
        }else {
            text(s,d,"Soul stones to spend",54,0xffffff);
            JsonObject bucket=null;
            for(var v:s.station.getAsJsonArray("buckets")) {
                var b=v.getAsJsonObject();int min=b.get("min_souls").getAsInt();
                if(min<=amount(s)&&(bucket==null||min>bucket.get("min_souls").getAsInt()))bucket=b;
            }
            text(s,d,bucket==null?"No eligible equipment bucket":"Bucket: "+bucket.get("bucket_id").getAsString()+" | Spend: "+amount(s),94,0xffdd77);
        }
        text(s,d,InputChannel.state.get("feedback").getAsString(),148,0xffdd77);
        JsonObject last=null;
        for(var event:InputChannel.state.getAsJsonArray("transactions")) {
            var p=event.getAsJsonObject().getAsJsonObject("payload");
            if(p.get("actor_uuid").getAsString().equals(s.actor))last=p;
        }
        if(last!=null) {
            var item=last.get("item_delta");
            String label=item.isJsonObject()?item.getAsJsonObject().get("item_id").getAsString():"New "+last.getAsJsonObject("actor_delta").get("species").getAsString();
            text(s,d,"Latest: "+label,170,0xffffff);
        }
        text(s,d,s.actions.busy()?"Queued / waiting | F7 to apply":"F7: apply one tick | Esc: close",210,0xffffff);
        EconomyDiagnostics.write(s,true);
    }
}
