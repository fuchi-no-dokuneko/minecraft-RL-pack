package mc.runtime;

import com.google.gson.*;
import java.util.*;

public final class StoragePages {
    record Page(JsonArray items,long tick,boolean enabled){}
    final Map<String,Page> pages=new LinkedHashMap<>();
    public void clear(){pages.clear();}
    public JsonObject read(Core c,JsonObject args) {
        String id=args.has("snapshot_id")?args.get("snapshot_id").getAsString():UUID.randomUUID().toString();
        if(!args.has("snapshot_id")) {
            pages.put(id,new Page(c.storage.stock.json(c),c.clock.tick,c.rules.flag("shared_storage_enabled")));
            while(pages.size()>8)pages.remove(pages.keySet().iterator().next());
        }
        var p=pages.get(id);if(p==null)throw new IllegalArgumentException("SNAPSHOT_EXPIRED");
        int cursor=args.has("cursor")?args.get("cursor").getAsInt():0;
        int size=args.has("page_size")?args.get("page_size").getAsInt():256;
        if(cursor<0||cursor>p.items.size()||size<1||size>256)throw new IllegalArgumentException("CONFIG_INVALID");
        int end=Math.min(cursor+size,p.items.size());var data=new JsonArray();
        for(int i=cursor;i<end;i++)data.add(p.items.get(i).deepCopy());
        return Events.fields("code","OK","shared_storage_id",c.worldId+":shared","world_uuid",c.worldId,
            "incarnation",c.incarnation,"episode_id",c.episode,"tick",p.tick,"snapshot_id",id,"enabled",p.enabled,
            "items",data,"total_items",p.items.size(),"cursor",cursor,"next_cursor",end<p.items.size()?end:null);
    }
}
