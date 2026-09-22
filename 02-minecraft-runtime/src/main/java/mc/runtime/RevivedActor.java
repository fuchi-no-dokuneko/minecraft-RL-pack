package mc.runtime;

import net.minecraft.entity.*;
import net.minecraft.entity.attribute.EntityAttributes;
import net.minecraft.item.ItemStack;
import java.util.List;

final class RevivedActor {
    static LivingEntity create(Core c,ActorState actor,Death death) {
        var old=actor.entity;
        var entity=ActorFactory.createAt(c,Dimensions.world(c,death.dimension),actor.id,actor.species,
            death.position,SpawnReason.COMMAND).entity;
        for(var slot:EquipmentSlot.values())entity.equipStack(slot,ItemStack.EMPTY);
        entity.refreshPositionAndAngles(death.position.x,death.position.y,death.position.z,old.getYaw(),old.getPitch());
        for(var key:List.of(EntityAttributes.GENERIC_MAX_HEALTH,EntityAttributes.GENERIC_ATTACK_DAMAGE,EntityAttributes.GENERIC_ARMOR)) {
            var from=old.getAttributeInstance(key);var to=entity.getAttributeInstance(key);
            if(from!=null&&to!=null)to.setBaseValue(from.getBaseValue());
        }
        return entity;
    }
}
