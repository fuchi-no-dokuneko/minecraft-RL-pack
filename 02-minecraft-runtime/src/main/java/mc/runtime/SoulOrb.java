package mc.runtime;

import net.minecraft.entity.ExperienceOrbEntity;
import net.minecraft.entity.player.PlayerEntity;
import net.minecraft.nbt.NbtCompound;
import net.minecraft.util.math.Vec3d;

public final class SoulOrb extends ExperienceOrbEntity {
    final Core core;
    public int count;
    public SoulOrb(Core core,Vec3d p,int count) {
        super(core.server.getOverworld(),p.x,p.y,p.z,1);this.core=core;this.count=count;
        addCommandTag("mc_soul");setVelocity(0,.1,0);setInvulnerable(true);
    }
    @Override public void tick() {
        super.tick();
        if(!getWorld().isClient&&!isRemoved())core.souls.attract(this);
    }
    @Override public void onPlayerCollision(PlayerEntity player) {}
    @Override public void writeCustomDataToNbt(NbtCompound nbt){super.writeCustomDataToNbt(nbt);nbt.putInt("soul_count",count);}
    @Override public void readCustomDataFromNbt(NbtCompound nbt){super.readCustomDataFromNbt(nbt);count=nbt.getInt("soul_count");}
}
