package mc.runtime.mixin;

import mc.runtime.RuntimeMod;
import net.minecraft.entity.*;
import net.minecraft.world.World;
import org.spongepowered.asm.mixin.Mixin;
import org.spongepowered.asm.mixin.injection.*;
import org.spongepowered.asm.mixin.injection.callback.CallbackInfo;

@Mixin(ExperienceOrbEntity.class)
public abstract class ExperienceRandom extends Entity {
    protected ExperienceRandom(EntityType<?> type,World world){super(type,world);}
    @Inject(method="<init>(Lnet/minecraft/entity/EntityType;Lnet/minecraft/world/World;)V",at=@At("TAIL"))
    private void seed(EntityType<?> type,World world,CallbackInfo ci) {
        var c=RuntimeMod.active;
        if(c!=null&&world==c.server.getOverworld())
            random.setSeed(c.randoms.get("native_xp").nextLong());
    }
}
