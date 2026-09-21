package mc.runtime;

import com.google.gson.*;
import java.util.Set;

public final class CameraConfig {
    public static JsonObject read(Core c,JsonObject input) {
        var camera=input.deepCopy();
        if(!Capabilities.full())throw new IllegalArgumentException("FEATURE_DISABLED");
        if(!camera.get("camera_id").getAsString().matches("[a-z0-9_-]{1,32}"))bad();
        if(!camera.has("mode"))camera.addProperty("mode","third_person");
        String mode=camera.get("mode").getAsString();
        if(!Set.of("fixed","free","first_person","third_person","tracking","top_down").contains(mode))bad();
        if(!camera.has("resource_pack_id"))camera.addProperty("resource_pack_id","vanilla");
        if(!Set.of("vanilla","training").contains(camera.get("resource_pack_id").getAsString()))throw new IllegalArgumentException("RESOURCE_PACK_UNAVAILABLE");
        if(mode.equals("fixed")||mode.equals("free")) {
            camera.remove("actor_uuid");
            var pose=camera.getAsJsonObject("pose");
            for(String key:new String[]{"x","y","z","yaw","pitch","fov"})finite(pose.get(key));
            if(Math.abs(pose.get("pitch").getAsDouble())>90)bad();
            fov(pose.get("fov"));
        } else {
            if(!camera.has("actor_uuid"))camera.addProperty("actor_uuid",c.actors.all.values().iterator().next().id);
        }
        if(camera.has("actor_uuid"))c.actors.require(camera.get("actor_uuid").getAsString());
        if(camera.has("dimension_id"))Dimensions.world(c,camera.get("dimension_id").getAsString());
        if(camera.has("fov"))fov(camera.get("fov"));
        if(camera.has("offset")) {
            var a=camera.getAsJsonArray("offset");if(a.size()!=3)bad();for(var n:a)finite(n);
            if(a.get(0).getAsDouble()==0&&a.get(1).getAsDouble()==1&&a.get(2).getAsDouble()==0)bad();
        }
        if(!camera.has("sample_interval_ticks"))camera.addProperty("sample_interval_ticks",1);
        double n=camera.get("sample_interval_ticks").getAsDouble();
        if(!Double.isFinite(n)||n<1||n%1!=0||n>Integer.MAX_VALUE)bad();
        return camera;
    }
    static void finite(JsonElement n){if(n==null||!Double.isFinite(n.getAsDouble()))bad();}
    static void fov(JsonElement n){finite(n);if(n.getAsDouble()<1||n.getAsDouble()>=179)bad();}
    static void bad(){throw new IllegalArgumentException("CONFIG_INVALID");}
}
