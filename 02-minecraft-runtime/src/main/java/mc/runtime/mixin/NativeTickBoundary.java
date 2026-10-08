package mc.runtime.mixin;

import mc.runtime.RuntimeMod;
import mc.runtime.RuntimeSafety;
import net.minecraft.server.MinecraftServer;
import net.minecraft.server.world.ServerWorld;
import java.util.function.BooleanSupplier;
import org.spongepowered.asm.mixin.Mixin;
import org.spongepowered.asm.mixin.injection.*;

/** Keep network/service processing alive while a failed simulation is quarantined. */
@Mixin(MinecraftServer.class)
public abstract class NativeTickBoundary {
    @Redirect(method="tickWorlds",at=@At(value="INVOKE",
        target="Lnet/minecraft/server/world/ServerWorld;tick(Ljava/util/function/BooleanSupplier;)V"))
    private void guardedWorldTick(ServerWorld world,BooleanSupplier keepTicking) {
        var c=RuntimeMod.active;
        if(c==null||c.server!=world.getServer())world.tick(keepTicking);
        else RuntimeSafety.world(c,()->world.tick(keepTicking));
    }
}
