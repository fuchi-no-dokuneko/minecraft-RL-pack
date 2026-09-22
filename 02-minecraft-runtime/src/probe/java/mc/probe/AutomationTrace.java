package mc.probe;

import mc.runtime.*;
import mc.runtime.mixin.ScheduledAccess;
import net.minecraft.block.Block;
import net.minecraft.nbt.NbtCompound;
import net.minecraft.world.tick.*;
import java.util.*;

public final class AutomationTrace {
    @SuppressWarnings("unchecked")
    static List<Object> queue() {
        var world=AutomationFixture.world;var result=new ArrayList<Object>();
        ((ScheduledAccess<Block>)world.getBlockTickScheduler()).schedulers().values().forEach(s->
            s.getQueueAsStream().filter(t->t.pos().equals(AutomationFixture.positions[3])).forEach(t->
                result.add(Map.of("remaining",t.triggerTick()-world.getTime(),"priority",t.priority().name()))));
        return result;
    }
    static Map<String,Object> state() {
        var result=new LinkedHashMap<String,Object>(Map.of("containers",AutomationFixture.containers().stream().map(NbtCompound::toString).toList(),
            "scheduled",queue(),"repeater",Trace.state(AutomationFixture.world.getBlockState(AutomationFixture.positions[3]))));
        if(Boolean.getBoolean("mc.probe.automation.events")) {
            result.put("piston",PistonFixture.read(AutomationFixture.world));
            var region=new Region("minecraft:the_nether",9,70,9,14,74,12);
            result.put("piston_snapshot",RegionBuilder.build(RuntimeMod.active,region,Set.of("scheduled_updates")).rows());
        }
        return result;
    }
}
