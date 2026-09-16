package lab.minecraft;

import com.google.gson.*;
import java.util.*;
import java.math.BigDecimal;
import java.nio.charset.StandardCharsets;
import java.security.MessageDigest;

public final class Canonical {
    private static final Gson GSON=new GsonBuilder().disableHtmlEscaping().create();
    public static String encode(JsonElement value){
        if(value.isJsonObject()){
            List<String> parts=new ArrayList<>();
            for(String key:new TreeSet<>(value.getAsJsonObject().keySet()))
                parts.add(GSON.toJson(key)+":"+encode(value.getAsJsonObject().get(key)));
            return "{"+String.join(",",parts)+"}";
        }
        if(value.isJsonArray()){
            List<String> parts=new ArrayList<>();for(var item:value.getAsJsonArray())parts.add(encode(item));
            return "["+String.join(",",parts)+"]";
        }
        if(value.isJsonPrimitive()&&value.getAsJsonPrimitive().isNumber())
            return new BigDecimal(value.getAsString()).stripTrailingZeros().toPlainString();
        return GSON.toJson(value);
    }
    public static String hash(JsonElement value){
        try{return HexFormat.of().formatHex(MessageDigest.getInstance("SHA-256").digest(encode(value).getBytes(StandardCharsets.UTF_8)));}
        catch(Exception e){throw new IllegalStateException(e);}
    }
}
