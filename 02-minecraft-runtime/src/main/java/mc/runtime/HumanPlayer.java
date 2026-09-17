package mc.runtime;

import com.mojang.authlib.GameProfile;
import net.minecraft.server.MinecraftServer;
import net.minecraft.server.world.ServerWorld;
import net.minecraft.server.network.ServerPlayerEntity;
import net.minecraft.network.packet.c2s.common.SyncedClientOptions;

public final class HumanPlayer extends ServerPlayerEntity {
    public long simulationUpdates;
    public HumanPlayer(MinecraftServer server,ServerWorld world,GameProfile profile) {
        this(server,world,profile,SyncedClientOptions.createDefault());
    }
    public HumanPlayer(MinecraftServer server,ServerWorld world,GameProfile profile,SyncedClientOptions options) {
        super(server,world,profile,options);
    }
    @Override public void onDeath(net.minecraft.entity.damage.DamageSource source) {
        super.onDeath(source);HumanLife.died(this);
    }
    @Override public boolean isLogicalSideForUpdatingMovement() { return true; }
    @Override public void move(net.minecraft.entity.MovementType type,net.minecraft.util.math.Vec3d movement) {
        var before=getPos();super.move(type,movement);var delta=getPos().subtract(before);
        handleFall(delta.x,delta.y,delta.z,isOnGround());tickFallStartPos();
    }
    @Override public void tick() {
        var core=RuntimeMod.active;
        if(core!=null&&!core.server.getTickManager().shouldTick())return;
        super.tick();
    }
    public void simulate() { simulationUpdates++;playerTick(); }
}
