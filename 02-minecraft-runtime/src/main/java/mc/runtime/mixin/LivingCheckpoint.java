package mc.runtime.mixin;

import net.minecraft.entity.LivingEntity;
import org.spongepowered.asm.mixin.Mixin;
import org.spongepowered.asm.mixin.gen.Accessor;
import org.spongepowered.asm.mixin.gen.Invoker;

@Mixin(LivingEntity.class)
public interface LivingCheckpoint {
    @Invoker("sendEquipmentChanges") void refreshEquipment();
    @Accessor("lastAttackedTicks") int attackTicks();
    @Accessor("lastAttackedTicks") void attackTicks(int ticks);
    @Accessor("lastDamageTaken") float damageTaken();
    @Accessor("lastDamageTaken") void damageTaken(float damage);
}
