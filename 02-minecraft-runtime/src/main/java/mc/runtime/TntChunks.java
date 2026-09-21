package mc.runtime;

import net.minecraft.server.world.ChunkTicketType;
import net.minecraft.server.world.ServerWorld;
import net.minecraft.util.math.*;
import java.util.Comparator;

public final class TntChunks {
    static final ChunkTicketType<String> TYPE=ChunkTicketType.create("mc_tnt",Comparator.<String>naturalOrder());
    public static void load(TntShot shot,Vec3d from,Vec3d to) {
        var world=(ServerWorld)shot.getWorld();var manager=world.getChunkManager();
        for(int x=Math.floorDiv((int)Math.floor(Math.min(from.x,to.x)),16);x<=Math.floorDiv((int)Math.floor(Math.max(from.x,to.x)),16);x++)
            for(int z=Math.floorDiv((int)Math.floor(Math.min(from.z,to.z)),16);z<=Math.floorDiv((int)Math.floor(Math.max(from.z,to.z)),16);z++) {
                var pos=new ChunkPos(x,z);
                if(shot.flightChunks.add(pos))manager.addTicket(TYPE,pos,2,shot.getUuidAsString());
                world.getChunk(x,z);
            }
    }
    public static void release(TntShot shot) {
        var manager=((ServerWorld)shot.getWorld()).getChunkManager();
        for(var pos:shot.flightChunks)manager.removeTicket(TYPE,pos,2,shot.getUuidAsString());
        shot.flightChunks.clear();
    }
}
