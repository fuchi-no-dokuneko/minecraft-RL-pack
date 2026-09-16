package mc.runtime.mixin;

import mc.runtime.HumanPlayer;
import com.mojang.authlib.GameProfile;
import net.minecraft.server.*;
import net.minecraft.server.world.ServerWorld;
import net.minecraft.server.network.ServerPlayerEntity;
import net.minecraft.network.packet.c2s.common.SyncedClientOptions;
import net.minecraft.entity.Entity;
import org.spongepowered.asm.mixin.Mixin;
import org.spongepowered.asm.mixin.injection.*;

@Mixin(PlayerManager.class)
public abstract class HumanRespawn {
    @Redirect(method="respawnPlayer",at=@At(value="NEW",target="net/minecraft/server/network/ServerPlayerEntity"))
    private ServerPlayerEntity create(MinecraftServer server,ServerWorld world,GameProfile profile,
        SyncedClientOptions options,ServerPlayerEntity old,boolean alive,Entity.RemovalReason reason) {
        return old instanceof HumanPlayer?new HumanPlayer(server,world,profile,options):
            new ServerPlayerEntity(server,world,profile,options);
    }
}
