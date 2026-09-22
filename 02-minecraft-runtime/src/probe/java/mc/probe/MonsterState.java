package mc.probe;

import mc.runtime.*;
import net.minecraft.entity.*;
import net.minecraft.registry.Registries;
import net.minecraft.entity.projectile.ProjectileEntity;
import net.minecraft.entity.projectile.thrown.PotionEntity;
import java.util.*;

final class MonsterState {
    static double rounded(double n){return Math.rint(n*1000000)/1000000;}
    static com.google.gson.JsonObject read(Core c) {
        var e=MonsterFixture.mob;var equipment=new TreeMap<String,Object>();
        for(var slot:EquipmentSlot.values()) {
            var stack=e.getEquippedStack(slot);
            if(!stack.isEmpty())equipment.put(slot.asString(),ItemData.encode(c,stack));
        }
        var effects=new TreeMap<String,Object>();
        e.getStatusEffects().forEach(s->effects.put(Registries.STATUS_EFFECT.getId(s.getEffectType().value()).toString(),
            List.of(s.getDuration(),s.getAmplifier())));
        var shots=new TreeMap<String,Integer>();
        for(var entity:c.server.getOverworld().iterateEntities())if(entity instanceof ProjectileEntity p&&p.getOwner()==e) {
            String key=p.getClass().getName();
            if(p instanceof PotionEntity potion)key+=ItemData.encode(c,potion.getStack());
            shots.merge(key,1,Integer::sum);
        }
        var p=e.getPos();var v=e.getVelocity();var target=MonsterFixture.target;
        return Events.fields("class",e.getClass().getName(),"type",Registries.ENTITY_TYPE.getId(e.getType()).toString(),
            "alive",e.isAlive(),"health",e.getHealth(),"max_health",e.getMaxHealth(),"armor",e.getArmor(),
            "position",List.of(rounded(p.x),rounded(p.y),rounded(p.z)),
            "velocity",List.of(rounded(v.x),rounded(v.y),rounded(v.z)),"equipment",equipment,
            "effects",effects,"shots",shots,"target_health",target==null?null:target.getHealth());
    }
}
