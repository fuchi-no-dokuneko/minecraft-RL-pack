package mc.probe;

import mc.probe.mixin.ScheduleAccess;
import net.minecraft.block.Block;
import net.minecraft.registry.Registries;
import net.minecraft.server.world.ServerWorld;
import net.minecraft.world.tick.*;
import java.util.*;

public final class QueueTrace {
    @SuppressWarnings("unchecked")
    public static List<Object> read(ServerWorld world) {
        var pending=new ArrayList<OrderedTick<Block>>();
        ((ScheduleAccess<Block>)world.getBlockTickScheduler()).schedulers().values().forEach(chunk->
            chunk.getQueueAsStream().forEach(t->{
                var p=t.pos();if(p.getX()>=-14&&p.getX()<=-6&&p.getY()>=63&&p.getY()<=66&&Math.abs(p.getZ())<=15)pending.add(t);
            }));
        pending.sort(Comparator.comparingLong((OrderedTick<Block> t)->t.triggerTick())
            .thenComparingInt(t->t.priority().getIndex()).thenComparingLong(OrderedTick::subTickOrder));
        var result=new ArrayList<Object>();
        for(var t:pending)result.add(Map.of("position",List.of(t.pos().getX(),t.pos().getY(),t.pos().getZ()),
            "block",Registries.BLOCK.getId(t.type()).toString(),"remaining_ticks",t.triggerTick()-world.getTime(),
            "priority",t.priority().name()));
        return result;
    }
}
