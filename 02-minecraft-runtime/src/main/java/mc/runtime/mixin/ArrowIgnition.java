package mc.runtime.mixin;

import mc.runtime.*;
import com.google.gson.JsonObject;
import net.minecraft.entity.Entity;
import net.minecraft.entity.projectile.PersistentProjectileEntity;
import net.minecraft.util.hit.EntityHitResult;
import org.spongepowered.asm.mixin.*;
import org.spongepowered.asm.mixin.injection.*;
import org.spongepowered.asm.mixin.injection.callback.CallbackInfo;

@Mixin(PersistentProjectileEntity.class)
public abstract class ArrowIgnition {
    @Unique private JsonObject mc$beforeFire;
    @Inject(method="onEntityHit",at=@At("HEAD"))
    private void begin(EntityHitResult hit,CallbackInfo ci){mc$beforeFire=FireOrigins.read(hit.getEntity());}
    @Redirect(method="onEntityHit",at=@At(value="INVOKE",target="Lnet/minecraft/entity/Entity;setOnFireFor(F)V"))
    private void ignite(Entity target,float seconds) {
        FireOrigins.ignite(target,seconds,EffectOrigins.source((Entity)(Object)this));
    }
    @Redirect(method="onEntityHit",at=@At(value="INVOKE",target="Lnet/minecraft/entity/Entity;setFireTicks(I)V"))
    private void restore(Entity target,int ticks) {
        target.setFireTicks(ticks);FireOrigins.set(target,mc$beforeFire);
    }
}
