package mc.probe;

import mc.runtime.*;
import net.minecraft.server.network.ServerPlayerEntity;
import net.minecraft.entity.*;
import net.minecraft.entity.effect.*;
import net.minecraft.item.Items;
import net.minecraft.util.math.*;
import net.minecraft.world.*;

final class PlayerWorldCases {
    static com.google.gson.JsonObject run(ServerPlayerEntity p,String kind) {
        var c=RuntimeMod.active;var a=c.actors.find(p);var w=p.getServerWorld();
        switch(kind) {
            case "armor_damage" -> {
                p.equipStack(EquipmentSlot.CHEST,Items.IRON_CHESTPLATE.getDefaultStack());
                p.damage(w.getDamageSources().mobAttack(EntityType.ZOMBIE.create(w)),10);
                if(p.getHealth()>=20||p.getEquippedStack(EquipmentSlot.CHEST).getDamage()==0)
                    throw new IllegalStateException("DAMAGE_NOT_APPLIED "+p.getHealth()+" "+p.getEquippedStack(EquipmentSlot.CHEST));
            }
            case "status_effect" -> p.addStatusEffect(new StatusEffectInstance(StatusEffects.POISON,100,1));
            case "boat" -> {
                var boat=EntityType.BOAT.create(w);boat.refreshPositionAndAngles(p.getX(),64,p.getZ()+1,0,0);w.spawnEntity(boat);
                if(a==null)p.interact(boat,net.minecraft.util.Hand.MAIN_HAND);
                else PlayerItems.run(c,a,Events.fields("operation_id","interact_entity","entity_uuid",boat.getUuidAsString()));
                if(p.getVehicle()!=boat)throw new IllegalStateException("NOT_MOUNTED");
                if(a==null)p.stopRiding();else PlayerItems.run(c,a,Events.fields("operation_id","dismount"));
                boat.discard();if(p.hasVehicle())throw new IllegalStateException("NOT_DISMOUNTED");
            }
            case "sleep" -> PlayerLifeCases.sleep(p);
            case "dimension" -> {
                var nether=c.server.getWorld(World.NETHER);
                p.teleportTo(new TeleportTarget(nether,new Vec3d(12.5,80,12.5),Vec3d.ZERO,0,0,TeleportTarget.NO_OP));
                if(p.getServerWorld()!=nether)throw new IllegalStateException("DIMENSION_NOT_CHANGED");
            }
            case "respawn" -> p=PlayerLifeCases.respawn(p);
        }
        return Events.fields("dimension",p.getServerWorld().getRegistryKey().getValue().toString(),
            "alive",p.isAlive(),"sleeping",p.isSleeping(),"mounted",p.hasVehicle(),
            "poison",p.hasStatusEffect(StatusEffects.POISON)?p.getStatusEffect(StatusEffects.POISON).getDuration():0);
    }
}
