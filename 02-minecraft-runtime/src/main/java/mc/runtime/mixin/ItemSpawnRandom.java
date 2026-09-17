package mc.runtime.mixin;

import mc.runtime.RuntimeMod;
import net.minecraft.entity.ItemEntity;
import net.minecraft.item.ItemStack;
import net.minecraft.util.math.random.Random;
import net.minecraft.world.World;
import org.spongepowered.asm.mixin.Mixin;
import org.spongepowered.asm.mixin.injection.*;

@Mixin(ItemEntity.class)
public abstract class ItemSpawnRandom {
    @Redirect(method="<init>(Lnet/minecraft/world/World;DDDLnet/minecraft/item/ItemStack;)V",
        at=@At(value="INVOKE",target="Lnet/minecraft/util/math/random/Random;nextDouble()D"))
    private static double velocity(Random original,World world,double x,double y,double z,ItemStack stack) {
        var c=RuntimeMod.active;
        return c!=null&&world==c.server.getOverworld()?c.randoms.get("item_velocity").nextDouble():original.nextDouble();
    }
}
