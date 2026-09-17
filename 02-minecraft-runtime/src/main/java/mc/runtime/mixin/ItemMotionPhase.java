package mc.runtime.mixin;

import mc.runtime.RuntimeMod;
import net.minecraft.entity.ItemEntity;
import net.minecraft.nbt.NbtCompound;
import org.spongepowered.asm.mixin.*;
import org.spongepowered.asm.mixin.injection.*;
import org.spongepowered.asm.mixin.injection.callback.CallbackInfo;

@Mixin(ItemEntity.class)
public abstract class ItemMotionPhase {
    @Unique private int mc$phase=-1;
    @Redirect(method="tick",at=@At(value="INVOKE",target="Lnet/minecraft/entity/ItemEntity;getId()I"))
    private int stablePhase(ItemEntity item) {
        var c=RuntimeMod.active;
        if(c==null||item.getWorld()!=c.server.getOverworld())return item.getId();
        if(mc$phase<0)mc$phase=c.randoms.get("item_phase").nextInt(4);
        return mc$phase;
    }
    @Inject(method="writeCustomDataToNbt",at=@At("TAIL"))
    private void save(NbtCompound tag,CallbackInfo ci) {
        tag.putInt("mc_motion_phase",mc$phase);
        tag.putInt("mc_motion_age",((ItemEntity)(Object)this).age);
    }
    @Inject(method="readCustomDataFromNbt",at=@At("TAIL"))
    private void load(NbtCompound tag,CallbackInfo ci) {
        if(tag.contains("mc_motion_phase"))mc$phase=tag.getInt("mc_motion_phase");
        if(tag.contains("mc_motion_age"))((ItemEntity)(Object)this).age=tag.getInt("mc_motion_age");
    }
}
