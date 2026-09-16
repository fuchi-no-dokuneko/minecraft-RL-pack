package mc.runtime.mixin;

import mc.runtime.RuntimeMod;
import net.minecraft.entity.mob.MobEntity;
import org.spongepowered.asm.mixin.Mixin;
import org.spongepowered.asm.mixin.injection.*;

@Mixin(MobEntity.class)
public abstract class ActorAiPhase {
    @Redirect(method="tickNewAi",at=@At(value="INVOKE",target="Lnet/minecraft/entity/mob/MobEntity;getId()I"))
    private int stableDecisionPhase(MobEntity mob) {
        var c=RuntimeMod.active;var actor=c==null?null:c.actors.find(mob);
        // Vanilla alternates goal discovery by age + network entity ID.
        // Actor identity keeps that cadence independent of Reset allocation.
        return actor==null?mob.getId():actor.id.hashCode()&1;
    }
}
