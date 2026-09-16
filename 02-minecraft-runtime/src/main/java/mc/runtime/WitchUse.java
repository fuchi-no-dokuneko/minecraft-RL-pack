package mc.runtime;

import net.minecraft.entity.mob.WitchEntity;
import net.minecraft.entity.EquipmentSlot;
import net.minecraft.entity.attribute.EntityAttributes;
import net.minecraft.component.type.PotionContentsComponent;
import net.minecraft.item.Items;
import net.minecraft.sound.SoundEvents;
import mc.runtime.mixin.WitchDrinking;

public final class WitchUse {
    public static void start(Core c,ActorState actor,String ability) {
        var witch=(WitchEntity)actor.entity;
        var stack=PotionContentsComponent.createStack(Items.POTION,WitchSelf.potion(ability));
        witch.equipStack(EquipmentSlot.MAINHAND,stack);
        int duration=stack.getMaxUseTime(witch);((WitchDrinking)witch).remaining(duration);witch.setDrinking(true);
        var attribute=witch.getAttributeInstance(EntityAttributes.GENERIC_MOVEMENT_SPEED);
        var penalty=WitchDrinking.penalty();attribute.removeModifier(penalty.id());attribute.addTemporaryModifier(penalty);
        witch.playSound(SoundEvents.ENTITY_WITCH_DRINK,1,.8f+witch.getRandom().nextFloat()*.4f);
        c.events.emit("SELF_ABILITY_STARTED",Events.fields("actor_uuid",actor.id,"ability_id",ability,
            "native_use_ticks",duration,"request_id",actor.skills.requestId));
    }
}
