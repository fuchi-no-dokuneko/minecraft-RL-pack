package mc.runtime;

import com.google.gson.*;
import net.minecraft.entity.*;
import net.minecraft.entity.damage.DamageSource;
import net.minecraft.item.ItemStack;

public final class DamageSourceData {
    public static JsonObject actor(Core c,Entity owner,ItemStack weapon) {
        var a=c.actors.find(owner);
        return Events.fields("source_kind",owner==null?"ENVIRONMENT":a==null?"VANILLA_ENTITY":"ACTOR",
            "source_actor_uuid",a==null?null:a.id,"source_life_index",a==null?null:a.life,
            "source_owner_entity_uuid",owner==null?null:owner.getUuidAsString(),
            "attack_tick",c.clock.tick,"weapon_snapshot",weapon==null||weapon.isEmpty()?null:ItemData.encode(c,weapon),
            "weapon_snapshot_coverage","COMPLETE");
    }
    public static JsonObject read(Core c,DamageSource source,LivingEntity victim) {
        var direct=source.getSource();JsonObject data;
        var effect=source.getAttacker()==null?EffectOrigins.current(victim):null;
        var fire=FireOrigins.damage(c,victim,source.getName());
        if(effect!=null)data=effect;
        else if(fire!=null)data=fire;
        else if(direct instanceof TntShot shot)data=shot.origin.deepCopy();
        else if(direct instanceof LaunchEvidence shot&&shot.mc$launch()!=null)data=shot.mc$launch().deepCopy();
        else {
            var owner=source.getAttacker();
            data=actor(c,owner,owner instanceof LivingEntity living?living.getMainHandStack():ItemStack.EMPTY);
            if(direct instanceof net.minecraft.entity.projectile.ProjectileEntity) {
                data.add("weapon_snapshot",JsonNull.INSTANCE);data.addProperty("weapon_snapshot_coverage","PENDING");
            }
            if(owner==null&&java.util.Set.of("magic","wither","onFire").contains(source.getName())) {
                data.addProperty("source_kind","UNRESOLVED_EFFECT");data.addProperty("weapon_snapshot_coverage","PENDING");
            }
        }
        data.addProperty("damage_type",source.getName());
        data.addProperty("damage_type_id",source.getTypeRegistryEntry().getKey().map(k->k.getValue().toString()).orElse(source.getName()));
        if(effect==null&&fire==null)data.addProperty("source_entity_uuid",direct==null?null:direct.getUuidAsString());
        return data;
    }
}
