package mc.runtime;

import com.google.gson.*;
import java.util.*;

public final class OccupancyView {
    static Set<String> cells(JsonArray points,Region region) {
        Set<String> out=new TreeSet<>();
        for(var value:points){var p=value.getAsJsonArray();if(SpatialPoint.read(p).dimension().equals(region.dimension())&&region.contains(p))
            out.add(p.get(0).getAsInt()+","+p.get(2).getAsInt());}
        return out;
    }
    static JsonArray array(Set<String> cells) {
        var out=new JsonArray();for(String cell:cells){var a=new JsonArray();
            for(String n:cell.split(","))a.add(Integer.parseInt(n));out.add(a);}return out;
    }
    public static JsonObject read(JsonObject state,Region region) {
        var out=new JsonObject();
        for(var entry:state.entrySet()) {
            var row=entry.getValue().getAsJsonObject();
            var current=cells(row.getAsJsonArray("current"),region);
            var visited=cells(row.getAsJsonArray("visited"),region);
            var added=new HashSet<>(visited);added.removeAll(cells(row.getAsJsonArray("previous"),region));
            out.add(entry.getKey(),Events.fields("current_cells",array(current),"visited_cells",array(visited),
                "current_count",current.size(),"visited_count",visited.size(),"new_cells",added.size(),
                "denominator",region.area(),"current_score",current.size()/(double)region.area(),
                "visited_score",visited.size()/(double)region.area()));
        }
        return out;
    }
}
