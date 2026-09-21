package mc.runtime;

import com.google.gson.*;
import java.util.*;

public final class Occupancy {
    final Core core;
    final Map<String,Set<SpatialPoint>> history=new TreeMap<>(),previous=new TreeMap<>();
    public Occupancy(Core core){this.core=core;}
    public void reset(){history.clear();previous.clear();update();beginStep();}
    public void beginStep(){previous.clear();history.forEach((s,p)->previous.put(s,new LinkedHashSet<>(p)));}
    public void update(){for(var a:core.actors.all.values())if(a.entity.isAlive())
        history.computeIfAbsent(a.species,k->new LinkedHashSet<>()).add(SpatialPoint.of(a.entity));}
    static JsonArray points(Set<SpatialPoint> values) {
        var out=new JsonArray();
        for(var p:values)out.add(p.json());
        return out;
    }
    public JsonObject state() {
        var result=new JsonObject();
        for(String s:java.util.List.of("skeleton_r","zombie_r","witch_r","creeper_r","human_r","human_s")) {
            Set<SpatialPoint> current=new LinkedHashSet<>();
            for(var a:core.actors.all.values())if(a.species.equals(s)&&a.entity.isAlive())current.add(SpatialPoint.of(a.entity));
            result.add(s,Events.fields("current",points(current),"visited",points(history.getOrDefault(s,Set.of())),
                "previous",points(previous.getOrDefault(s,Set.of()))));
        }
        return result;
    }
}
