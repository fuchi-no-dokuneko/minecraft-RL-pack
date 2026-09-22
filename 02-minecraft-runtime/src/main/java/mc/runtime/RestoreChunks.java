package mc.runtime;

import mc.runtime.mixin.WorldEntities;
import net.minecraft.nbt.*;
import net.minecraft.server.world.*;
import net.minecraft.util.math.*;
import java.util.*;

final class RestoreChunks {
    private static final ChunkTicketType<ChunkPos> TICKET=ChunkTicketType.create("mc_restore",
        Comparator.comparingLong(ChunkPos::toLong));
    private static final Map<ServerWorld,Set<ChunkPos>> required=new LinkedHashMap<>();
    static void prepare(Core c) {
        for(var key:List.of("actors","extras")) {
            var list=c.pendingRestore.getList(key,NbtElement.COMPOUND_TYPE);
            for(int i=0;i<list.size();i++) {
                var n=list.getCompound(i);var p=n.getCompound("entity").getList("Pos",NbtElement.DOUBLE_TYPE);
                var w=Dimensions.world(c,n.contains("dimension")?n.getString("dimension"):Dimensions.OVERWORLD);
                var pos=new ChunkPos(BlockPos.ofFloored(p.getDouble(0),p.getDouble(1),p.getDouble(2)));
                if(w==c.server.getOverworld())Readiness.include(w,pos);
                else if(required.computeIfAbsent(w,k->new LinkedHashSet<>()).add(pos))
                    w.getChunkManager().addTicket(TICKET,pos,2,pos);
            }
        }
    }
    static boolean complete() {
        for(var entry:required.entrySet()) {
            var manager=((WorldEntities)entry.getKey()).entities();
            for(var p:entry.getValue())if(!manager.isLoaded(p.toLong()))return false;
        }
        return true;
    }
    static void release() {
        required.forEach((w,positions)->positions.forEach(p->w.getChunkManager().removeTicket(TICKET,p,2,p)));
        required.clear();
    }
}
