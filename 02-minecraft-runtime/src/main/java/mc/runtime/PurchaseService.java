package mc.runtime;

import com.google.gson.*;
import java.util.Random;

public final class PurchaseService {
    public static JsonObject prepare(Core c,ActorState actor,JsonObject args,Random random) {
        EconomyStations.check(c,actor,args,false);EconomyRules.positiveInt(args.get("soul_amount"));
        int amount=args.get("soul_amount").getAsInt();JsonObject bucket=null;
        for(var value:c.rules.data.getAsJsonArray("purchase_buckets")) {
            var b=value.getAsJsonObject();int threshold=b.get("min_souls").getAsInt();
            if(threshold<=amount&&(bucket==null||threshold>bucket.get("min_souls").getAsInt()))bucket=b;
        }
        if(bucket==null)throw new IllegalArgumentException("NO_BUCKET");
        if(actor.skills.souls<amount)throw new IllegalArgumentException("INSUFFICIENT_RESOURCE");
        var item=Weighted.draw(bucket.getAsJsonArray("items"),random).getAsJsonObject();
        var stack=ItemData.decode(c,item);
        if(!ItemData.fits((HumanPlayer)actor.entity,stack))throw new IllegalArgumentException("NO_CAPACITY");
        return Events.fields("cost",amount,"bucket_id",bucket.get("bucket_id"),"item",ItemData.encode(c,stack));
    }
    public static JsonObject execute(Core c,ActorState actor,JsonObject plan) {
        var stack=ItemData.decode(c,plan.getAsJsonObject("item"));
        var player=(HumanPlayer)actor.entity;var inventory=InventoryTransfer.copy(player);
        InventoryTransfer.add(inventory,stack,stack.getCount());
        InventoryTransfer.apply(player,inventory);
        int amount=plan.get("cost").getAsInt();actor.skills.souls-=amount;
        return Events.fields("resource_delta",-amount,"item_delta",plan.get("item"),"bucket_id",plan.get("bucket_id"));
    }
}
