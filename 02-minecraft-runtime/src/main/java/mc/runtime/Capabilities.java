package mc.runtime;

import com.google.gson.*;
import java.io.*;
import java.nio.charset.StandardCharsets;
import java.util.*;

public final class Capabilities {
    private static final JsonArray catalog=load();
    static JsonElement read(String name) throws IOException {
        try(var stream=Capabilities.class.getResourceAsStream("/capabilities/"+name)) {
            if(stream==null)throw new IOException("Missing capability "+name);
            return JsonParser.parseReader(new InputStreamReader(stream,StandardCharsets.UTF_8));
        }
    }
    static JsonArray load() {
        try {
            var entries=new JsonArray();
            for(var file:read("index.json").getAsJsonArray())entries.add(read(file.getAsString()));
            return entries;
        }catch(IOException e){throw new IllegalStateException("CAPABILITY_LOAD_FAILED",e);}
    }
    public static boolean full(){return System.getProperty("mc.composition","full").equals("full");}
    public static JsonArray modules() {
        var out=new JsonArray();
        for(String name:List.of("contracts","world","actors","economy","metrics","control","control_platform","mcp_platform"))out.add(name);
        if(full()){out.add("camera");out.add("webui");}return out;
    }
    public static JsonArray available(Core c,boolean ids) {
        var out=new JsonArray();
        for(var value:catalog) {
            var e=value.getAsJsonObject();
            if(e.has("requires_camera")&&!full())continue;
            if(e.has("enabled_by")&&!c.rules.flag(e.get("enabled_by").getAsString()))continue;
            out.add(ids?e.get("capability_id"):e.deepCopy());
        }
        return out;
    }
    public static JsonObject read(Core c) {
        return Events.fields("code","OK","world_uuid",c.worldId,"incarnation",c.incarnation,
            "episode_id",c.episode,"tick",c.clock.tick,"composition",full()?"full":"control",
            "modules",modules(),"capabilities",available(c,false),"effective_settings",c.rules.data,
            "configuration_schema",SettingSchema.forWorld(c),
            "features",Events.fields("shared_storage",c.rules.flag("shared_storage_enabled"),
                "training_potions",c.rules.flag("training_potions_enabled"),"camera",full()));
    }
}
