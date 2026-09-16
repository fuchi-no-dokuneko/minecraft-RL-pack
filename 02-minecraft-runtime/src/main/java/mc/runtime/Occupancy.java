package mc.runtime;

import com.google.gson.*;
import net.minecraft.util.math.BlockPos;
import java.util.*;

public final class Occupancy {
    final Core core;
    final Map<String,Set<BlockPos>> history=new TreeMap<>(),previous=new TreeMap<>();
    public Occupancy(Core core){this.core=core;}
    public void reset(){history.clear();previous.clear();update();beginStep();}
    public void beginStep(){previous.clear();history.forEach((s,p)->previous.put(s,new LinkedHashSet<>(p)));}
    public void update(){for(var a:core.actors.all.values())if(a.entity.isAlive())
        history.computeIfAbsent(a.species,k->new LinkedHashSet<>()).add(a.entity.getBlockPos());}
    static JsonArray points(Set<BlockPos> values) {
        var out=new JsonArray();
        for(var p:values)out.add(new Gson().toJsonTree(new int[]{p.getX(),p.getY(),p.getZ()}));
        return out;
    }
    public JsonObject state() {
        var result=new JsonObject();
        for(String s:java.util.List.of("skeleton_r","zombie_r","witch_r","creeper_r","human_r","human_s")) {
            Set<BlockPos> current=new LinkedHashSet<>();
            for(var a:core.actors.all.values())if(a.species.equals(s)&&a.entity.isAlive())current.add(a.entity.getBlockPos());
            result.add(s,Events.fields("current",points(current),"visited",points(history.getOrDefault(s,Set.of())),
                "previous",points(previous.getOrDefault(s,Set.of()))));
        }
        return result;
    }
}
