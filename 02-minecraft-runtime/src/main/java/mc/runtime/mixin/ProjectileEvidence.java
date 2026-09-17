package mc.runtime.mixin;

import mc.runtime.LaunchEvidence;
import com.google.gson.JsonObject;
import net.minecraft.entity.projectile.ProjectileEntity;
import org.spongepowered.asm.mixin.*;
import org.spongepowered.asm.mixin.injection.*;
import org.spongepowered.asm.mixin.injection.callback.CallbackInfo;
import net.minecraft.nbt.NbtCompound;
import com.google.gson.JsonParser;

@Mixin({ProjectileEntity.class,net.minecraft.entity.AreaEffectCloudEntity.class})
public abstract class ProjectileEvidence implements LaunchEvidence {
    @Unique private JsonObject mc$origin;
    public JsonObject mc$launch(){return mc$origin;}
    public void mc$launch(JsonObject value){if(mc$origin==null)mc$origin=value;}
    @Inject(method="writeCustomDataToNbt",at=@At("TAIL"))
    private void save(NbtCompound nbt,CallbackInfo info) {
        if(mc$origin!=null)nbt.putString("mc_launch_evidence",mc$origin.toString());
    }
    @Inject(method="readCustomDataFromNbt",at=@At("TAIL"))
    private void load(NbtCompound nbt,CallbackInfo info) {
        if(nbt.contains("mc_launch_evidence"))mc$origin=JsonParser.parseString(nbt.getString("mc_launch_evidence")).getAsJsonObject();
    }
}
