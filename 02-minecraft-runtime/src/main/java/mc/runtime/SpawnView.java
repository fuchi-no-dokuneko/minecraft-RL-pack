package mc.runtime;

import com.google.gson.*;
import java.util.*;

public final class SpawnView {
    public static JsonObject read(SpawnManager m) {
        var regions=new JsonArray();
        for(var r:m.regions) {
            var species=new JsonObject();
            for(String s:new TreeSet<>(Species.MONSTERS))species.add(s,Events.fields("alive",m.alive(s,r),
                "world_alive",m.alive(s,null),"remaining",m.remaining(s,r),"effective_rate",m.rate(r,s)));
            regions.add(Events.fields("region_id",r.id(),"region",r.bounds().json(),"priority",r.priority(),
                "item_multiplier",m.effects.multiplier(r.id()),"species",species));
        }
        return Events.fields("regions",regions,"effects",m.effects.json(),"ledger",m.ledger.json(),
            "max_supported_effective_rate",SpawnRules.MAX_RATE,"rate_unit","attempts per region per 1200 ticks");
    }
}
