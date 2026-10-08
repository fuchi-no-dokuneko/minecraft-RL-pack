package mc.runtime;

import mc.runtime.mixin.CreeperCheckpoint;
import net.minecraft.entity.LivingEntity;
import net.minecraft.entity.mob.CreeperEntity;
import net.minecraft.nbt.NbtCompound;

final class CreeperTransient {
    static void write(LivingEntity entity,NbtCompound n) {
        if(!(entity instanceof CreeperEntity creeper))return;
        var access=(CreeperCheckpoint)creeper;var state=new NbtCompound();
        state.putInt("current",access.fuse());state.putInt("previous",access.previous());
        state.putInt("heads",access.heads());state.putInt("speed",creeper.getFuseSpeed());
        n.put("creeper_fuse",state);
    }
    static void read(LivingEntity entity,NbtCompound n) {
        if(!(entity instanceof CreeperEntity creeper)||!n.contains("creeper_fuse"))return;
        var state=n.getCompound("creeper_fuse");var access=(CreeperCheckpoint)creeper;
        access.fuse(state.getInt("current"));access.previous(state.getInt("previous"));
        access.heads(state.getInt("heads"));creeper.setFuseSpeed(state.getInt("speed"));
    }
}
