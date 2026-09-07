package lab.minecraft;

import com.google.gson.*;

public final class Json {
    public static final Gson GSON = new Gson();
    public static JsonObject object(Object value) {
        return GSON.toJsonTree(value).getAsJsonObject();
    }
    public static JsonObject parse(String value) {
        return value.isBlank() ? new JsonObject() : JsonParser.parseString(value).getAsJsonObject();
    }
    public static String str(JsonObject o, String key, String fallback) {
        return o.has(key) ? o.get(key).getAsString() : fallback;
    }
    public static int num(JsonObject o, String key, int fallback) {
        return o.has(key) ? o.get(key).getAsInt() : fallback;
    }
}
