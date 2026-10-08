package mc.runtime.mixin;

import net.minecraft.entity.Entity;
import net.minecraft.server.network.*;
import org.spongepowered.asm.mixin.*;
import org.spongepowered.asm.mixin.injection.*;
import org.spongepowered.asm.mixin.injection.callback.CallbackInfo;
import java.util.Set;

/** Observers replicate the loaded world; camera coverage is not player range. */
@Mixin(targets="net.minecraft.server.world.ServerChunkLoadingManager$EntityTracker")
public abstract class ObserverTracking {
    @Shadow @Final private Entity entity;
    @Shadow @Final private EntityTrackerEntry entry;
    @Shadow @Final private Set<PlayerAssociatedNetworkHandler> listeners;
    @Inject(method="updateTrackedStatus(Lnet/minecraft/server/network/ServerPlayerEntity;)V",at=@At("HEAD"),cancellable=true)
    private void observer(ServerPlayerEntity player,CallbackInfo ci) {
        if(!player.getCommandTags().contains("mc_observer"))return;
        boolean visible=entity!=player&&entity.getWorld()==player.getWorld()&&!entity.isRemoved()&&entity.canBeSpectated(player);
        if(visible) {
            if(listeners.add(player.networkHandler))entry.startTracking(player);
        } else if(listeners.remove(player.networkHandler))entry.stopTracking(player);
        ci.cancel();
    }
}
