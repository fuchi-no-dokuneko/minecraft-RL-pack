package mc.runtime;

import com.google.gson.*;
import net.minecraft.nbt.NbtCompound;
import java.nio.charset.StandardCharsets;

public final class StateJson {
    static final Gson GSON=new Gson();
    public static void put(NbtCompound nbt,String name,Object value) {
        nbt.putByteArray(name,GSON.toJson(value).getBytes(StandardCharsets.UTF_8));
    }
    public static JsonElement get(NbtCompound nbt,String name) {
        return JsonParser.parseString(new String(nbt.getByteArray(name),StandardCharsets.UTF_8));
    }
    public static <T> T read(NbtCompound nbt,String name,Class<T> type) {
        return GSON.fromJson(get(nbt,name),type);
    }
}
