package mc.camera.mixin;

import mc.camera.HumanAppearance;
import net.minecraft.client.network.AbstractClientPlayerEntity;
import net.minecraft.client.util.SkinTextures;
import org.spongepowered.asm.mixin.Mixin;
import org.spongepowered.asm.mixin.injection.*;
import org.spongepowered.asm.mixin.injection.callback.CallbackInfoReturnable;

@Mixin(AbstractClientPlayerEntity.class)
public abstract class HumanSkin {
    @Inject(method="getSkinTextures",at=@At("HEAD"),cancellable=true)
    private void actorSkin(CallbackInfoReturnable<SkinTextures> result) {
        var player=(AbstractClientPlayerEntity)(Object)this;
        var skin=HumanAppearance.skin(player.getUuidAsString());
        if(skin!=null)result.setReturnValue(skin);
    }
}
