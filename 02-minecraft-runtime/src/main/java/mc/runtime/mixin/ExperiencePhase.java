package mc.runtime.mixin;

import mc.runtime.RuntimeMod;
import net.minecraft.entity.*;
import net.minecraft.world.World;
import net.minecraft.nbt.NbtCompound;
import org.spongepowered.asm.mixin.*;
import org.spongepowered.asm.mixin.injection.*;
import org.spongepowered.asm.mixin.injection.callback.CallbackInfo;

@Mixin(ExperienceOrbEntity.class)
public abstract class ExperiencePhase {
    @Unique private int mc$mergePhase=-1;
    @Inject(method="<init>(Lnet/minecraft/entity/EntityType;Lnet/minecraft/world/World;)V",at=@At("TAIL"))
    private void initialize(EntityType<?> type,World world,CallbackInfo ci) {
        var c=RuntimeMod.active;
        if(c!=null&&world==c.server.getOverworld())
            mc$mergePhase=c.randoms.get("xp_merge_phase").nextInt(40);
    }
    @Unique private static int phase(ExperienceOrbEntity orb) {
        int value=((ExperiencePhase)(Object)orb).mc$mergePhase;
        return value<0?orb.getId():value;
    }
    @Redirect(method="isMergeable(Lnet/minecraft/entity/ExperienceOrbEntity;)Z",
        at=@At(value="INVOKE",target="Lnet/minecraft/entity/ExperienceOrbEntity;getId()I"))
    private int ownPhase(ExperienceOrbEntity orb){return phase(orb);}
    @Redirect(method="isMergeable(Lnet/minecraft/entity/ExperienceOrbEntity;II)Z",
        at=@At(value="INVOKE",target="Lnet/minecraft/entity/ExperienceOrbEntity;getId()I"))
    private static int otherPhase(ExperienceOrbEntity orb){return phase(orb);}
    @Inject(method="writeCustomDataToNbt",at=@At("TAIL"))
    private void save(NbtCompound tag,CallbackInfo ci) {
        tag.putInt("mc_xp_merge_phase",mc$mergePhase);
        tag.putInt("mc_xp_tick_age",((Entity)(Object)this).age);
    }
    @Inject(method="readCustomDataFromNbt",at=@At("TAIL"))
    private void load(NbtCompound tag,CallbackInfo ci) {
        if(tag.contains("mc_xp_merge_phase"))mc$mergePhase=tag.getInt("mc_xp_merge_phase");
        if(tag.contains("mc_xp_tick_age"))((Entity)(Object)this).age=tag.getInt("mc_xp_tick_age");
    }
}
