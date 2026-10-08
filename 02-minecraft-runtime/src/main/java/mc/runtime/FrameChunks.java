package mc.runtime;

import com.google.gson.JsonArray;
import net.minecraft.server.network.ServerPlayerEntity;
import net.minecraft.network.packet.s2c.play.ChunkDataS2CPacket;
import net.minecraft.server.world.ServerWorld;
import net.minecraft.util.math.BlockPos;
import net.minecraft.util.math.ChunkPos;
import java.util.*;

public final class FrameChunks {
    static final FrameUpdates<ServerPlayerEntity> updates=new FrameUpdates<>();
    public static void changed(ServerWorld world,BlockPos pos) {
        if(RuntimeMod.active!=null)updates.changed(world.getRegistryKey().getValue().toString(),
            ChunkPos.toLong(pos.getX()>>4,pos.getZ()>>4));
    }
    public static JsonArray flush(Core c,ServerWorld world,JsonArray chunks,List<ServerPlayerEntity> audience) {
        String dimension=world.getRegistryKey().getValue().toString(),epoch=c.episode+":"+dimension;
        var sent=new JsonArray();
        for(var item:chunks) {
            var pos=item.getAsJsonArray();int x=pos.get(0).getAsInt(),z=pos.get(1).getAsInt();
            long key=ChunkPos.toLong(x,z);
            var targets=audience.stream().filter(p->updates.needed(p,epoch,dimension,key)).toList();
            if(targets.isEmpty())continue;
            var packet=new ChunkDataS2CPacket(world.getChunk(x,z),world.getChunkManager().getLightingProvider(),null,null);
            for(var player:targets) {
                player.networkHandler.sendPacket(packet);updates.sent(player,epoch,dimension,key);
            }
            sent.add(Events.fields("x",x,"z",z,"revision",updates.version(dimension,key)));
        }
        return sent;
    }
}
