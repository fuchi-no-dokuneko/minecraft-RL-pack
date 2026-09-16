package mc.runtime;

import com.mojang.authlib.GameProfile;
import net.minecraft.server.MinecraftServer;
import net.minecraft.server.world.ServerWorld;
import net.minecraft.server.network.ServerPlayerEntity;
import net.minecraft.network.packet.c2s.common.SyncedClientOptions;

public final class HumanPlayer extends ServerPlayerEntity {
    public long simulationUpdates;
    public HumanPlayer(MinecraftServer server,ServerWorld world,GameProfile profile) {
        super(server,world,profile,SyncedClientOptions.createDefault());
    }
    @Override public boolean isLogicalSideForUpdatingMovement() { return true; }
    @Override public void tick() {
        var core=RuntimeMod.active;
        if(core!=null&&!core.server.getTickManager().shouldTick())return;
        super.tick();
    }
    public void simulate() { simulationUpdates++;playerTick(); }
}
