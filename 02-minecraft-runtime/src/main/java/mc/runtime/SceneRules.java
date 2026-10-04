package mc.runtime;

import com.google.gson.*;
import java.util.*;

public final class SceneRules {
    public static void check(JsonObject j) {
        for(String k:List.of("world_region","score_region","target_region","foundation","castle_template",
            "required_chunks","play_tick_rate","random_tick_speed","human_template","map_width","map_height"))
            if(!j.has(k))throw new IllegalArgumentException("CONFIG_MISSING "+k);
        var world=Region.bounds(j.getAsJsonObject("world_region"));
        var score=Region.bounds(j.getAsJsonObject("score_region"));
        var target=Region.bounds(j.getAsJsonObject("target_region"));
        for(var r:List.of(world,score,target)) {
            if(!r.dimension().equals(Dimensions.OVERWORLD)||r.ymin()< -64||r.ymax()>320)WorldSettings.bad();
        }
        if(world.xmax()-world.xmin()!=world.zmax()-world.zmin()||world.area()>262144)WorldSettings.bad();
        inside(world,score);inside(score,target);
        var f=j.getAsJsonObject("foundation");SpawnRules.integer(f.get("top_y"),-59,317);
        if(f.getAsJsonArray("layers").size()!=6)WorldSettings.bad();
        f.getAsJsonArray("layers").forEach(v->WorldSettings.block(v.getAsString()));
        if(world.ymin()!=f.get("top_y").getAsInt()+1)WorldSettings.bad();
        double rate=j.get("play_tick_rate").getAsDouble();
        if(!Double.isFinite(rate)||rate<1||rate>10000)WorldSettings.bad();
        for(String k:List.of("random_tick_speed","map_width","map_height"))
            SpawnRules.integer(j.get(k),k.equals("random_tick_speed")?0:1,k.equals("random_tick_speed")?Integer.MAX_VALUE:8192);
        TemplatePlacement.validate(j,world);SceneChunks.validate(j);HumanTemplate.check(j.getAsJsonObject("human_template"));
    }
    static void inside(Region a,Region b) {
        if(!a.contains(b.xmin(),b.ymin(),b.zmin())||!a.contains(b.xmax()-1,b.ymax()-1,b.zmax()-1))WorldSettings.bad();
    }
}
