package mc.runtime;

import mc.runtime.mixin.*;
import net.minecraft.server.world.ServerWorld;
import net.minecraft.util.math.*;
import net.minecraft.world.tick.*;
import java.util.stream.*;

final class ScheduledQueues {
    @SuppressWarnings("unchecked")
    static <T> Stream<OrderedTick<T>> stream(ServerWorld w,WorldTickScheduler<T> scheduler,long chunk) {
        var queue=((ScheduledAccess<T>)scheduler).schedulers().get(chunk);
        if(queue==null)return Stream.empty();
        var pending=((ChunkScheduledAccess<T>)queue).pendingTicks();
        var saved=pending==null?Stream.<OrderedTick<T>>empty():IntStream.range(0,pending.size())
            .mapToObj(i->pending.get(i).createOrderedTick(w.getTime(),i-pending.size()));
        return Stream.concat(saved,queue.getQueueAsStream());
    }
    static void clear(ServerWorld w,BlockBox box) {
        clearPending(w.getBlockTickScheduler(),box);clearPending(w.getFluidTickScheduler(),box);
        w.getBlockTickScheduler().clearNextTicks(box);w.getFluidTickScheduler().clearNextTicks(box);
    }
    @SuppressWarnings("unchecked")
    private static <T> void clearPending(WorldTickScheduler<T> scheduler,BlockBox box) {
        var chunks=((ScheduledAccess<T>)scheduler).schedulers();
        for(int x=box.getMinX()>>4;x<=box.getMaxX()>>4;x++)for(int z=box.getMinZ()>>4;z<=box.getMaxZ()>>4;z++) {
            var queue=chunks.get(ChunkPos.toLong(x,z));if(queue==null)continue;
            var access=(ChunkScheduledAccess<T>)queue;var pending=access.pendingTicks();
            if(pending==null||pending.isEmpty())continue;
            var remaining=new java.util.ArrayList<>(pending);
            if(remaining.removeIf(t->{
                if(!box.contains(t.pos()))return false;
                access.identities().remove(OrderedTick.create(t.type(),t.pos()));return true;
            }))access.pendingTicks(remaining);
        }
    }
}
