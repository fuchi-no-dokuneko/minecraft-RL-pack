package mc.runtime;

import net.minecraft.server.network.ServerPlayerEntity;
import net.minecraft.network.packet.s2c.play.ChunkDataS2CPacket;
import net.minecraft.server.world.ServerWorld;
import net.minecraft.util.math.BlockPos;
import net.minecraft.util.math.ChunkPos;
import java.util.*;

public final class FrameChunks {
    static final Set<Long> dirty=new HashSet<>();
    static boolean initial=true;
    public static void changed(ServerWorld world,BlockPos pos) {
        var c=RuntimeMod.active;
        if(c!=null&&world==c.server.getOverworld())dirty.add(ChunkPos.toLong(pos.getX()>>4,pos.getZ()>>4));
    }
    public static void flush(Core c) {
        var world=c.server.getOverworld();
        for(var item:Readiness.chunks()) {
            var pos=item.getAsJsonArray();int x=pos.get(0).getAsInt(),z=pos.get(1).getAsInt();
            if(!initial&&!dirty.contains(ChunkPos.toLong(x,z)))continue;
            var packet=new ChunkDataS2CPacket(world.getChunk(x,z),world.getChunkManager().getLightingProvider(),null,null);
            for(var player:c.server.getPlayerManager().getPlayerList())
                if(player.getCommandTags().contains("mc_observer"))player.networkHandler.sendPacket(packet);
        }
        dirty.clear();initial=false;
    }
}
