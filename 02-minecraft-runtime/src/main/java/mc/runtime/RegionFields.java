package mc.runtime;

import com.google.gson.JsonObject;
import java.util.*;

public final class RegionFields {
    public static final Set<String> ALL=Set.of("blocks","block_entities","containers","living_entities","items",
        "equipment","redstone","scheduled_updates","light","terrain","module_state");
    public static Set<String> read(JsonObject args) {
        if(!args.has("fields"))return ALL;
        var fields=new HashSet<String>();args.getAsJsonArray("fields").forEach(v->{
            String field=v.getAsString();if(!ALL.contains(field))throw new IllegalArgumentException("FIELD_UNKNOWN");fields.add(field);
        });return fields;
    }
    public static boolean blocks(Set<String> fields) {
        return !Collections.disjoint(fields,Set.of("blocks","block_entities","containers","redstone","light"));
    }
    public static boolean entities(Set<String> fields) {
        return !Collections.disjoint(fields,Set.of("living_entities","items","equipment"));
    }
    public static JsonObject coverage(Set<String> fields,boolean lighting) {
        var result=new JsonObject();ALL.forEach(f->result.addProperty(f,"PENDING"));
        if(blocks(fields))for(String f:List.of("blocks","block_entities","containers","redstone","light"))result.addProperty(f,"COMPLETE");
        if(entities(fields))for(String f:List.of("living_entities","items","equipment"))result.addProperty(f,"COMPLETE");
        for(String f:List.of("terrain","scheduled_updates","module_state"))if(fields.contains(f))result.addProperty(f,"COMPLETE");
        if(lighting)result.addProperty("light","PENDING");return result;
    }
}
