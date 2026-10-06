package mc.runtime;

import com.google.gson.JsonArray;
import mc.runtime.mixin.ScheduledAccess;
import net.minecraft.world.tick.*;
import net.minecraft.registry.Registries;
import java.util.*;
import java.util.function.Function;

public final class ScheduledRecords {
    public static void add(Core c,Region r,JsonArray rows) {
        var w=Dimensions.world(c,r.dimension());
        read(c,r,rows,w.getBlockTickScheduler(),"block",v->Registries.BLOCK.getId(v).toString());
        read(c,r,rows,w.getFluidTickScheduler(),"fluid",v->Registries.FLUID.getId(v).toString());
        int order=0;
        for(var event:((mc.runtime.mixin.BlockEventAccess)w).pendingBlockEvents()) {
            var p=event.pos();int index=order++;
            if(r.contains(p.getX(),p.getY(),p.getZ()))rows.add(Events.fields("kind","scheduled_update",
                "source","block_event","type_id",Registries.BLOCK.getId(event.block()).toString(),
                "position",new int[]{p.getX(),p.getY(),p.getZ()},"event_type",event.type(),
                "event_data",event.data(),"queue_order",index));
        }
    }
    @SuppressWarnings("unchecked")
    static <T> void read(Core c,Region r,JsonArray rows,WorldTickScheduler<T> scheduler,String source,Function<T,String> name) {
        var pending=new ArrayList<OrderedTick<T>>();
        var world=Dimensions.world(c,r.dimension());
        ((ScheduledAccess<T>)scheduler).schedulers().keySet().forEach((long chunk)->ScheduledQueues.stream(world,scheduler,chunk).forEach(t->{
            var p=t.pos();if(r.contains(p.getX(),p.getY(),p.getZ()))pending.add(t);
        }));
        pending.sort(Comparator.comparingLong((OrderedTick<T> t)->t.triggerTick()).thenComparingInt(t->t.priority().getIndex()).thenComparingLong(OrderedTick::subTickOrder));
        for(var t:pending) {
            var p=t.pos();rows.add(Events.fields("kind","scheduled_update","source",source,"type_id",name.apply(t.type()),
                "position",new int[]{p.getX(),p.getY(),p.getZ()},"native_trigger_tick",t.triggerTick(),
                "episode_trigger_tick",c.clock.tick+t.triggerTick()-Dimensions.world(c,r.dimension()).getTime(),
                "priority",t.priority().name(),"sub_tick_order",t.subTickOrder()));
        }
    }
}
