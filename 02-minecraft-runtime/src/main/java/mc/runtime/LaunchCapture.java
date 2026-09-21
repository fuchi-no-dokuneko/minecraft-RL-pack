package mc.runtime;

import net.fabricmc.fabric.api.event.lifecycle.v1.ServerEntityEvents;
import net.minecraft.entity.projectile.*;
import net.minecraft.entity.projectile.thrown.ThrownItemEntity;
import net.minecraft.item.ItemStack;

public final class LaunchCapture {
    public static void install() {
        ServerEntityEvents.ENTITY_LOAD.register((entity,world)->{
            var c=RuntimeMod.active;
            if(c==null||!c.ready||entity.isRemoved()||!(entity instanceof ProjectileEntity p))return;
            if(((LaunchEvidence)p).mc$launch()!=null)return;
            ItemStack weapon=ItemStack.EMPTY;
            if(p instanceof PersistentProjectileEntity arrow)weapon=arrow.getWeaponStack();
            else if(p instanceof ThrownItemEntity item)weapon=item.getStack();
            var data=DamageSourceData.actor(c,p.getOwner(),weapon);
            data.addProperty("source_entity_uuid",p.getUuidAsString());
            data.addProperty("projectile_type",net.minecraft.registry.Registries.ENTITY_TYPE.getId(p.getType()).toString());
            ((LaunchEvidence)p).mc$launch(data);
            if(!data.get("source_actor_uuid").isJsonNull())c.events.emit("PROJECTILE_LAUNCHED",data.deepCopy());
        });
    }
}
