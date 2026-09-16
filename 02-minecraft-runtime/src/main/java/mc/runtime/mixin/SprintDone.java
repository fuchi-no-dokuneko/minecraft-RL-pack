package mc.runtime.mixin;
import net.minecraft.server.ServerTickManager;
import org.spongepowered.asm.mixin.Mixin;
import org.spongepowered.asm.mixin.gen.Invoker;

@Mixin(ServerTickManager.class)
public interface SprintDone {
    @Invoker("finishSprinting") void completeSprint();
}
