package mc.runtime;

import com.google.gson.JsonObject;
import net.minecraft.entity.effect.StatusEffectInstance;

public interface EffectEvidence {
    JsonObject mc$origin();
    void mc$origin(JsonObject value);
    StatusEffectInstance mc$hidden();
}
