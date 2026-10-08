package mc.runtime;

import net.minecraft.nbt.*;
import net.minecraft.registry.Registry;
import net.minecraft.server.world.ServerWorld;
import net.minecraft.util.Identifier;
import net.minecraft.util.math.BlockPos;
import net.minecraft.world.tick.*;
import java.util.Comparator;

final class TerrainTicks {
    static <T> NbtList capture(ServerWorld world,WorldTickScheduler<T> scheduler,long chunk,Registry<T> registry) {
        return capture(world,scheduler,chunk,registry,null);
    }
    static <T> NbtList capture(ServerWorld world,WorldTickScheduler<T> scheduler,long chunk,Registry<T> registry,
            net.minecraft.world.chunk.WorldChunk loaded) {
        var out=new NbtList();
        ScheduledQueues.stream(world,scheduler,chunk).filter(t->TerrainReset.outside(world,t.pos())).sorted(
            Comparator.comparingLong((OrderedTick<T> t)->t.triggerTick()).thenComparingInt(t->t.priority().getIndex())
                .thenComparingLong(OrderedTick::subTickOrder)).forEach(t->{
                    TerrainReset.capture(world,t.pos(),loaded);out.add(encode(world,t,registry));
                });
        return out;
    }
    static <T> NbtList captureAt(ServerWorld w,WorldTickScheduler<T> scheduler,BlockPos p,Registry<T> registry) {
        var out=new NbtList();long chunk=net.minecraft.util.math.ChunkPos.toLong(p.getX()>>4,p.getZ()>>4);
        ScheduledQueues.stream(w,scheduler,chunk).filter(t->t.pos().equals(p))
            .forEach(t->out.add(encode(w,t,registry)));return out;
    }
    private static <T> NbtCompound encode(ServerWorld w,OrderedTick<T> t,Registry<T> registry) {
        var n=new NbtCompound();n.putString("type",registry.getId(t.type()).toString());n.putLong("position",t.pos().asLong());
        n.putLong("delay",t.triggerTick()-w.getTime());n.putInt("priority",t.priority().getIndex());
        n.putLong("order",t.subTickOrder());return n;
    }
    static <T> void restore(ServerWorld world,WorldTickScheduler<T> scheduler,NbtList list,Registry<T> registry) {
        for(int i=0;i<list.size();i++) {
            var n=list.getCompound(i);
            scheduler.scheduleTick(new OrderedTick<>(registry.get(Identifier.of(n.getString("type"))),
                BlockPos.fromLong(n.getLong("position")),world.getTime()+n.getLong("delay"),
                TickPriority.byIndex(n.getInt("priority")),n.getLong("order")));
        }
    }
}
