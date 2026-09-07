package lab.minecraft;

import java.util.*;
import net.minecraft.util.math.*;
import net.minecraft.registry.Registries;
import net.minecraft.world.tick.*;
import lab.minecraft.mixin.BlockEventsAccessor;

public final class PendingUpdates {
    public static Map<String,Object> get(Hub h,BlockPos lo,BlockPos hi){
        return get(h.world(),lo,hi);
    }
    public static Map<String,Object> get(net.minecraft.server.world.ServerWorld world,BlockPos lo,BlockPos hi){
        BlockBox box=BlockBox.create(lo,hi);List<Object> blocks=new ArrayList<>(),fluids=new ArrayList<>(),events=new ArrayList<>();
        for(int x=lo.getX()>>4;x<=hi.getX()>>4;x++)for(int z=lo.getZ()>>4;z<=hi.getZ()>>4;z++){
            var chunk=world.getChunk(x,z);
            var bt=(ChunkTickScheduler<net.minecraft.block.Block>)chunk.getBlockTickScheduler();
            bt.getQueueAsStream().filter(t->box.contains(t.pos())).sorted(OrderedTick.TRIGGER_TICK_COMPARATOR)
                .forEach(t->blocks.add(entry(t,Registries.BLOCK.getId(t.type()).toString())));
            var ft=(ChunkTickScheduler<net.minecraft.fluid.Fluid>)chunk.getFluidTickScheduler();
            ft.getQueueAsStream().filter(t->box.contains(t.pos())).sorted(OrderedTick.TRIGGER_TICK_COMPARATOR)
                .forEach(t->fluids.add(entry(t,Registries.FLUID.getId(t.type()).toString())));
        }
        var accessor=(BlockEventsAccessor)world;
        var both=new ArrayList<>(accessor.rl$getSyncedEvents());both.addAll(accessor.rl$getBlockEvents());
        for(var e:both)if(box.contains(e.pos()))events.add(Map.of("x",e.pos().getX(),"y",e.pos().getY(),"z",e.pos().getZ(),
            "block",Registries.BLOCK.getId(e.block()).toString(),"type",e.type(),"data",e.data()));
        return Map.of("pending_block_ticks",blocks,"pending_fluid_ticks",fluids,"pending_block_events",events);
    }
    private static Object entry(OrderedTick<?> t,String type){
        return Map.of("x",t.pos().getX(),"y",t.pos().getY(),"z",t.pos().getZ(),"type",type,
            "trigger_tick",t.triggerTick(),"priority",t.priority().getIndex(),"order",t.subTickOrder());
    }
    public static void clear(Hub h){
        clear(h.world());
    }
    public static void clear(net.minecraft.server.world.ServerWorld world){
        var box=new BlockBox(-8,-64,-8,23,-54,23);
        world.getBlockTickScheduler().clearNextTicks(box);world.getFluidTickScheduler().clearNextTicks(box);
        var a=(BlockEventsAccessor)world;a.rl$getSyncedEvents().removeIf(e->box.contains(e.pos()));
        a.rl$getBlockEvents().removeIf(e->box.contains(e.pos()));
    }
}
