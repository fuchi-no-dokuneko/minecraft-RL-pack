package mc.runtime;

import com.google.gson.JsonParser;
import net.minecraft.entity.effect.StatusEffectInstance;
import net.minecraft.nbt.NbtCompound;

public final class EffectNbt {
    public static NbtCompound write(StatusEffectInstance effect) {
        var n=new NbtCompound();var e=(EffectEvidence)effect;
        if(e.mc$origin()!=null)n.putString("origin",e.mc$origin().toString());
        if(e.mc$hidden()!=null)n.put("hidden",write(e.mc$hidden()));return n;
    }
    public static void read(StatusEffectInstance effect,NbtCompound n) {
        var e=(EffectEvidence)effect;
        if(n.contains("origin"))e.mc$origin(JsonParser.parseString(n.getString("origin")).getAsJsonObject());
        if(e.mc$hidden()!=null&&n.contains("hidden"))read(e.mc$hidden(),n.getCompound("hidden"));
    }
}
