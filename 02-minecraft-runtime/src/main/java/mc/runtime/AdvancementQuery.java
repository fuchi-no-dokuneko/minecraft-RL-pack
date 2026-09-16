package mc.runtime;

import com.google.gson.*;
import net.minecraft.util.Identifier;
import java.util.*;

public final class AdvancementQuery {
    public static JsonObject read(Core c,JsonObject args) {
        var a=c.actors.require(args.get("actor_uuid").getAsString());
        if(!(a.entity instanceof HumanPlayer p))throw new IllegalArgumentException("ACTOR_KIND_UNSUPPORTED");
        var loader=c.server.getAdvancementLoader();
        var entries=new ArrayList<>(loader.getAdvancements());
        if(args.has("advancement_id")) {
            var entry=loader.get(Identifier.of(args.get("advancement_id").getAsString()));
            if(entry==null)throw new IllegalArgumentException("ADVANCEMENT_UNKNOWN");
            entries.clear();entries.add(entry);
        }
        entries.sort(Comparator.comparing(e->e.id().toString()));
        int cursor=args.has("cursor")?args.get("cursor").getAsInt():0;
        int size=args.has("page_size")?args.get("page_size").getAsInt():64;
        if(cursor<0||cursor>entries.size()||size<1||size>256)throw new IllegalArgumentException("CONFIG_INVALID");
        var items=new JsonArray();int end=Math.min(cursor+size,entries.size());
        for(int i=cursor;i<end;i++)items.add(a.achievements.read(p,entries.get(i)));
        return Events.fields("code","OK","world_uuid",c.worldId,"episode_id",c.episode,"tick",c.clock.tick,
            "actor_uuid",a.id,"player_uuid",p.getUuidAsString(),"total_experience",p.totalExperience,
            "advancements",items,"total",entries.size(),"next_cursor",end<entries.size()?end:null);
    }
}
