package mc.runtime.mixin;

import mc.runtime.AchievementJournal;
import net.minecraft.advancement.*;
import net.minecraft.server.network.ServerPlayerEntity;
import org.spongepowered.asm.mixin.*;
import org.spongepowered.asm.mixin.injection.*;
import org.spongepowered.asm.mixin.injection.callback.CallbackInfoReturnable;

@Mixin(PlayerAdvancementTracker.class)
public abstract class AdvancementAudit {
    @Shadow private ServerPlayerEntity owner;
    @Inject(method="grantCriterion",at=@At("RETURN"))
    private void granted(AdvancementEntry entry,String criterion,CallbackInfoReturnable<Boolean> result) {
        if(result.getReturnValue())AchievementJournal.granted(owner,entry,criterion);
    }
}
