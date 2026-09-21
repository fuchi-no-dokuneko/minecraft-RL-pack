package mc.runtime;

import com.google.gson.JsonArray;
import net.minecraft.server.network.ServerPlayerEntity;
import net.minecraft.network.packet.s2c.play.ChunkDataS2CPacket;
import net.minecraft.server.world.ServerWorld;
import net.minecraft.util.math.BlockPos;
import net.minecraft.util.math.ChunkPos;
import java.util.*;

public final class FrameChunks {
    static final Map<String,Set<Long>> dirty=new HashMap<>();
    static final Map<ServerPlayerEntity,String> seen=new WeakHashMap<>();
    public static void changed(ServerWorld world,BlockPos pos) {
        if(RuntimeMod.active!=null)dirty.computeIfAbsent(world.getRegistryKey().getValue().toString(),k->new HashSet<>())
            .add(ChunkPos.toLong(pos.getX()>>4,pos.getZ()>>4));
    }
    public static void flush(Core c,ServerWorld world,JsonArray chunks,List<ServerPlayerEntity> audience) {
        String dimension=world.getRegistryKey().getValue().toString(),epoch=c.episode+":"+dimension;
        var updates=dirty.computeIfAbsent(dimension,k->new HashSet<>());
        boolean initial=audience.stream().anyMatch(p->!epoch.equals(seen.get(p)));
        for(var item:chunks) {
            var pos=item.getAsJsonArray();int x=pos.get(0).getAsInt(),z=pos.get(1).getAsInt();
            long key=ChunkPos.toLong(x,z);if(!initial&&!updates.contains(key))continue;
            var packet=new ChunkDataS2CPacket(world.getChunk(x,z),world.getChunkManager().getLightingProvider(),null,null);
            audience.forEach(p->p.networkHandler.sendPacket(packet));updates.remove(key);
        }
        audience.forEach(p->seen.put(p,epoch));
    }
}
