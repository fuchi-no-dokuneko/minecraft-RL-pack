package mc.runtime;

import com.google.gson.*;
import java.util.Set;

public final class TaskConfig {
    static void defaults(JsonObject value) {
        if(!value.has("exploration"))value.addProperty("exploration",.01);
        if(!value.has("success"))value.addProperty("success",20);
    }
    public static JsonObject prepare(Core c,JsonObject args) {
        var value=args.has("task_definition")?args.getAsJsonObject("task_definition").deepCopy():
            args.has("scene")?new JsonObject():c.taskDefinition.deepCopy();
        defaults(value);
        if(!Set.of("exploration","success","stop_spec","environment").containsAll(value.keySet()))bad();
        if(value.has("environment")&&!value.get("environment").isJsonObject())bad();
        for(String key:Set.of("exploration","success")) {
            var field=value.get(key);
            if(!field.isJsonPrimitive()||!field.getAsJsonPrimitive().isNumber()||!Double.isFinite(field.getAsDouble()))bad();
        }
        var stop=args.getAsJsonObject("stop_spec");
        if(value.has("stop_spec")&&!value.get("stop_spec").equals(stop)&&args.has("task_definition"))bad();
        value.add("stop_spec",stop.deepCopy());return value;
    }
    public static JsonObject view(Core c) {
        var value=c.taskDefinition.deepCopy();defaults(value);
        var stop=c.stops.baseline.deepCopy();
        if(stop.has("actor_uuid")&&stop.get("actor_uuid").getAsString().isEmpty())stop.remove("actor_uuid");
        value.add("stop_spec",stop);return value;
    }
    static void bad(){throw new IllegalArgumentException("CONFIG_INVALID");}
}
