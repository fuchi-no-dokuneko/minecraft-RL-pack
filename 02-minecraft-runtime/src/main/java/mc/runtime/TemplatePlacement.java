package mc.runtime;

import com.google.gson.*;
import net.minecraft.util.math.BlockPos;
import java.util.*;

public final class TemplatePlacement {
    static Set<BlockPos> blocks(JsonObject config) {
        var out=new LinkedHashSet<BlockPos>();var origin=WorldSettings.vector(config.getAsJsonArray("placement_origin"));
        if(config.get("template_id").getAsString().equals("castle_smoke"))
            CastleTemplate.blocks().forEach(p->out.add(p.add(origin.getX(),origin.getY()-64,origin.getZ())));
        else for(var p:config.getAsJsonArray("blocks"))out.add(WorldSettings.vector(p.getAsJsonArray()).add(origin));
        return out;
    }
    public static Set<BlockPos> blocks(Rules rules){return blocks(rules.data.getAsJsonObject("castle_template"));}
    public static void validate(JsonObject rules,Region world) {
        var j=rules.getAsJsonObject("castle_template");String id=j.get("template_id").getAsString();
        if(!Set.of("castle_smoke","inline").contains(id))WorldSettings.bad();
        WorldSettings.block(j.get("material").getAsString());
        var o=WorldSettings.vector(j.getAsJsonArray("placement_origin"));
        if(o.getY()!=rules.getAsJsonObject("foundation").get("top_y").getAsInt()+1)WorldSettings.bad();
        if(id.equals("inline")) {
            if(!j.has("blocks")||!j.has("entrance")||!j.has("center"))WorldSettings.bad();
            int count=j.getAsJsonArray("blocks").size();
            if(count<1||count>10000||blocks(j).size()!=count)WorldSettings.bad();
            for(String key:List.of("entrance","center")) {
                var p=WorldSettings.vector(j.getAsJsonArray(key)).add(o);
                if(!world.contains(p.getX(),p.getY(),p.getZ())||blocks(j).contains(p))WorldSettings.bad();
            }
        }
        for(var p:blocks(j))if(!world.contains(p.getX(),p.getY(),p.getZ()))WorldSettings.bad();
    }
}
