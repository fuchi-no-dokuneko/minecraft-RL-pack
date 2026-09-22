package mc.probe;

import mc.runtime.*;
import com.google.gson.JsonObject;
import java.util.*;

final class DimensionReloadResult {
    static void write(Core c,JsonObject before,Object restored) {
        var caster=c.actors.require(UUID.nameUUIDFromBytes("potion_dimensions:caster".getBytes()).toString());
        var target=c.actors.require(UUID.nameUUIDFromBytes("potion_dimensions:target".getBytes()).toString());
        var shadow=c.actors.require(UUID.nameUUIDFromBytes("potion_dimensions:shadow".getBytes()).toString());
        var events=c.events.after(0);int hits=0,revives=0;
        for(var value:events){String type=value.getAsJsonObject().get("event_type").getAsString();
            if(type.equals("POTION_HIT"))hits++;if(type.equals("REVIVED"))revives++;}
        boolean pass=hits==1&&revives==1&&target.life==2&&target.entity.isAlive()&&shadow.life==1&&!shadow.entity.isAlive()
            &&target.entity.getWorld()==caster.entity.getWorld();
        Trace.write("dimension_reload-result.json",Trace.gson.toJson(Events.fields("status",pass?"PASS":"FAIL",
            "before",before,"restored",restored,"after",DimensionReloadFixture.state(c),"events",events)),false);
    }
}
