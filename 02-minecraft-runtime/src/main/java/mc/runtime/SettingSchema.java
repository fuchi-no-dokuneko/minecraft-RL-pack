package mc.runtime;

import com.google.gson.*;
import java.io.*;
import java.nio.charset.StandardCharsets;

final class SettingSchema {
    private static final JsonObject schema=load();
    static JsonElement read(String name) throws IOException {
        try(var stream=SettingSchema.class.getResourceAsStream("/settings/"+name)) {
            if(stream==null)throw new IOException("Missing setting "+name);
            return JsonParser.parseReader(new InputStreamReader(stream,StandardCharsets.UTF_8));
        }
    }
    static JsonObject load() {
        try {
            var result=new JsonObject();var properties=new JsonObject();var defs=new JsonObject();
            for(var file:read("index.json").getAsJsonArray()) {
                var part=read(file.getAsString()).getAsJsonObject();
                if(part.has("properties"))merge(properties,part.getAsJsonObject("properties"));
                if(part.has("$defs"))merge(defs,part.getAsJsonObject("$defs"));
            }
            result.addProperty("$schema","https://json-schema.org/draft/2020-12/schema");
            result.addProperty("type","object");result.add("properties",properties);result.add("$defs",defs);
            result.addProperty("additionalProperties",false);var required=new JsonArray();
            properties.keySet().forEach(required::add);result.add("required",required);
            result.addProperty("description","Effective gameplay settings. Native validation also checks registries, AABB ordering, pool totals, unique IDs, tick integrality and resource limits.");
            return result;
        }catch(IOException e){throw new IllegalStateException("SETTING_SCHEMA_LOAD_FAILED",e);}
    }
    static void merge(JsonObject into,JsonObject part) {
        part.entrySet().forEach(e->{
            if(into.has(e.getKey()))throw new IllegalStateException("DUPLICATE_SETTING");
            into.add(e.getKey(),e.getValue());
        });
    }
    static JsonObject forWorld(Core c) {
        if(!schema.getAsJsonObject("properties").keySet().equals(c.rules.data.keySet()))
            throw new IllegalStateException("SETTING_SCHEMA_MISMATCH");
        return schema.deepCopy();
    }
}
