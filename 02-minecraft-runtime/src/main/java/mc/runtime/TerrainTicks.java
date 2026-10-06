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
                    TerrainReset.capture(world,t.pos(),loaded);var n=new NbtCompound();
                    n.putString("type",registry.getId(t.type()).toString());n.putLong("position",t.pos().asLong());
                    n.putLong("delay",t.triggerTick()-world.getTime());n.putInt("priority",t.priority().getIndex());
                    n.putLong("order",t.subTickOrder());out.add(n);
                });
        return out;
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
