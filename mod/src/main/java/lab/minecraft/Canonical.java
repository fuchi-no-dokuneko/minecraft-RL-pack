package lab.minecraft;

import com.google.gson.*;
import java.util.*;
import java.nio.charset.StandardCharsets;
import java.security.MessageDigest;

public final class Canonical {
    private static final Gson GSON=new GsonBuilder().disableHtmlEscaping().create();
    public static JsonElement sorted(JsonElement value){
        if(value.isJsonObject()){
            var out=new JsonObject();var keys=new TreeSet<>(value.getAsJsonObject().keySet());
            for(String key:keys)out.add(key,sorted(value.getAsJsonObject().get(key)));return out;
        }
        if(value.isJsonArray()){
            var out=new JsonArray();for(var v:value.getAsJsonArray())out.add(sorted(v));return out;
        }
        return value;
    }
    public static String hash(JsonElement value){
        try{return HexFormat.of().formatHex(MessageDigest.getInstance("SHA-256").digest(GSON.toJson(sorted(value)).getBytes(StandardCharsets.UTF_8)));}
        catch(Exception e){throw new IllegalStateException(e);}
    }
}
