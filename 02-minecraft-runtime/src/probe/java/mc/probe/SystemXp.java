package mc.probe;

import mc.runtime.Events;
import net.minecraft.entity.ExperienceOrbEntity;
import net.minecraft.nbt.NbtCompound;
import com.google.gson.JsonObject;

public final class SystemXp {
    public static JsonObject read(ExperienceOrbEntity orb) {
        var tag=new NbtCompound();orb.writeCustomDataToNbt(tag);
        return Events.fields("value",tag.getShort("Value"),"count",tag.getInt("Count"),
            "age",tag.getShort("Age"),"merge_phase",tag.getInt("mc_xp_merge_phase"));
    }
}
