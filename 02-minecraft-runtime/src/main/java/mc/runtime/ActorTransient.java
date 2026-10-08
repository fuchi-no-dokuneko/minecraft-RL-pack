package mc.runtime;

import mc.runtime.mixin.*;
import net.minecraft.entity.LivingEntity;
import net.minecraft.nbt.NbtCompound;

public final class ActorTransient {
    public static void write(LivingEntity e,NbtCompound n) {
        EntityRandomState.write(e,n);
        CreeperTransient.write(e,n);
        var access=(LivingCheckpoint)e;
        n.putInt("attack_ticks",access.attackTicks());n.putFloat("damage_taken",access.damageTaken());
        n.putInt("regen_ticks",e.timeUntilRegen);n.putFloat("body_yaw",e.bodyYaw);n.putFloat("head_yaw",e.headYaw);
        n.putFloat("limb_speed",e.limbAnimator.getSpeed());n.putFloat("limb_previous",e.limbAnimator.getSpeed(0));
        n.putFloat("limb_position",e.limbAnimator.getPos());
        if(e instanceof HumanPlayer)n.putInt("join_ticks",((PlayerCheckpoint)e).joinTicks());
    }
    public static void read(LivingEntity e,NbtCompound n) {
        EntityRandomState.read(e,n);
        CreeperTransient.read(e,n);
        var access=(LivingCheckpoint)e;access.refreshEquipment();
        access.attackTicks(n.getInt("attack_ticks"));access.damageTaken(n.getFloat("damage_taken"));
        e.timeUntilRegen=n.getInt("regen_ticks");e.bodyYaw=e.prevBodyYaw=n.getFloat("body_yaw");
        e.headYaw=e.prevHeadYaw=n.getFloat("head_yaw");
        e.limbAnimator.setSpeed(n.getFloat("limb_speed"));
        var limb=(LimbCheckpoint)e.limbAnimator;limb.previousSpeed(n.getFloat("limb_previous"));limb.position(n.getFloat("limb_position"));
        if(e instanceof HumanPlayer)((PlayerCheckpoint)e).joinTicks(n.getInt("join_ticks"));
    }
}
