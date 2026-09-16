package mc.runtime.mixin;

import mc.runtime.*;
import net.minecraft.entity.mob.CreeperEntity;
import org.spongepowered.asm.mixin.Mixin;
import org.spongepowered.asm.mixin.injection.*;
import org.spongepowered.asm.mixin.injection.callback.CallbackInfo;

@Mixin(CreeperEntity.class)
public abstract class CreeperEvents {
    @Inject(method="explode",at=@At("HEAD"))
    private void explosion(CallbackInfo callback) {
        var c=RuntimeMod.active;if(c==null)return;
        var entity=(CreeperEntity)(Object)this;var actor=c.actors.find(entity);if(actor==null)return;
        c.events.emit("CREEPER_EXPLODE",Events.fields("actor_uuid",actor.id,"life_index",actor.life,
            "position",new double[]{entity.getX(),entity.getY(),entity.getZ()},
            "command_source_event_id",actor.skills.commandEvent));
    }
}
