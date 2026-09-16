package mc.camera;

import com.google.gson.JsonObject;

public final class FirstPersonTarget {
    public static String hidden(JsonObject fence) {
        var c=fence.getAsJsonObject("camera");
        if(!c.has("mode")||!c.get("mode").getAsString().equals("first_person"))return "";
        for(var item:fence.getAsJsonArray("actors")) {
            var a=item.getAsJsonObject();
            if(!c.has("actor_uuid")||a.get("actor_uuid").equals(c.get("actor_uuid")))return a.get("entity_uuid").getAsString();
        }
        return "";
    }
}
