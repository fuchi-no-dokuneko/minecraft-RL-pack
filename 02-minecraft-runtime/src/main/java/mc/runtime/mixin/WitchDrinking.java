package mc.runtime.mixin;

import net.minecraft.entity.mob.WitchEntity;
import net.minecraft.entity.attribute.EntityAttributeModifier;
import org.spongepowered.asm.mixin.Mixin;
import org.spongepowered.asm.mixin.gen.Accessor;

@Mixin(WitchEntity.class)
public interface WitchDrinking {
    @Accessor("drinkTimeLeft") int remaining();
    @Accessor("drinkTimeLeft") void remaining(int ticks);
    @Accessor("DRINKING_SPEED_PENALTY_MODIFIER")
    static EntityAttributeModifier penalty(){throw new AssertionError();}
}
