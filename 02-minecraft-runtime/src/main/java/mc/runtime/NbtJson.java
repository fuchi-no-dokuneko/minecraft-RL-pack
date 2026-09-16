package mc.runtime;

import com.google.gson.JsonElement;
import com.mojang.serialization.*;
import net.minecraft.nbt.*;

public final class NbtJson {
    public static JsonElement encode(NbtElement nbt) {return Dynamic.convert(NbtOps.INSTANCE,JsonOps.INSTANCE,nbt);}
}
