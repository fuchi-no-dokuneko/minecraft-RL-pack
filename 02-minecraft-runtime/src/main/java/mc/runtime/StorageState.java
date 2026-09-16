package mc.runtime;

import com.google.gson.*;
import net.minecraft.world.PersistentState;
import net.minecraft.nbt.NbtCompound;
import net.minecraft.registry.RegistryWrapper;
import java.nio.charset.StandardCharsets;

public final class StorageState extends PersistentState {
    public JsonArray items=new JsonArray(),initial=new JsonArray();
    public boolean initialized,enabled=true,initialEnabled=true;
    public static StorageState read(NbtCompound nbt,RegistryWrapper.WrapperLookup lookup) {
        var s=new StorageState();s.items=JsonParser.parseString(new String(nbt.getByteArray("items"),StandardCharsets.UTF_8)).getAsJsonArray();
        s.initial=JsonParser.parseString(new String(nbt.getByteArray("initial"),StandardCharsets.UTF_8)).getAsJsonArray();
        s.enabled=nbt.getBoolean("enabled");s.initialEnabled=nbt.getBoolean("initial_enabled");s.initialized=true;return s;
    }
    public NbtCompound writeNbt(NbtCompound nbt,RegistryWrapper.WrapperLookup lookup) {
        nbt.putByteArray("items",items.toString().getBytes(StandardCharsets.UTF_8));
        nbt.putByteArray("initial",initial.toString().getBytes(StandardCharsets.UTF_8));
        nbt.putBoolean("enabled",enabled);nbt.putBoolean("initial_enabled",initialEnabled);return nbt;
    }
    public static Type<StorageState> type(){return new Type<>(StorageState::new,StorageState::read,null);}
}
