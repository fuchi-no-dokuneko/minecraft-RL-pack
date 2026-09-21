package mc.runtime;

import com.google.gson.*;

public final class DamageQuery {
    static long number(JsonObject args,String key,long fallback,long min,long max) {
        if(!args.has(key))return fallback;
        var value=args.getAsJsonPrimitive(key);double n=value.getAsDouble();
        if(!value.isNumber()||!Double.isFinite(n)||n%1!=0||n<min||n>max)throw new IllegalArgumentException("CONFIG_INVALID");
        return value.getAsLong();
    }
    public static JsonObject read(Core c,JsonObject args) {
        var snapshot=args.has("snapshot_id")?c.snapshots.get(args.get("snapshot_id").getAsString()).snapshot():c.snapshot();
        if(!snapshot.get("episode_id").getAsString().equals(c.episode))throw new IllegalArgumentException("STALE_EPISODE");
        var region=DamageRegion.read(args,snapshot);
        Dimensions.world(c,region.dimension());
        long upper=snapshot.getAsJsonObject("damage_ledger").get("last_event_seq").getAsLong();
        long after=number(args,"after",0,0,upper);int size=(int)number(args,"page_size",100,1,100);
        var page=new JsonArray();double total=0;int count=0;Long next=null;boolean complete=true;
        for(var event:c.damage.entries) {
            long seq=event.get("event_seq").getAsLong();if(seq>upper)break;
            var data=event.getAsJsonObject("payload");
            if(!data.get("dimension_id").getAsString().equals(region.dimension())||!region.contains(data.getAsJsonArray("position")))continue;
            total+=data.get("damage").getAsDouble();count++;
            complete&=data.get("weapon_snapshot_coverage").getAsString().equals("COMPLETE");
            if(seq<=after)continue;
            if(page.size()<size)page.add(event.deepCopy());
            else next=page.get(page.size()-1).getAsJsonObject().get("event_seq").getAsLong();
        }
        var result=Events.fields("code","OK","event_count",count,"total_damage",total,
            "region",region.json(),"region_id",args.has("region_id")?args.get("region_id"):null,
            "next_cursor",next,"ledger_cursor",upper,"weapon_snapshot_coverage",complete?"COMPLETE":"PENDING");
        result.add("events",page);
        for(String key:java.util.List.of("snapshot_id","world_uuid","incarnation","episode_id","tick"))result.add(key,snapshot.get(key));
        return result;
    }
}
