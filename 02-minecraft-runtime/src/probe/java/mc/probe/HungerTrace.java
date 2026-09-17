package mc.probe;

import mc.runtime.*;
import net.minecraft.server.network.ServerPlayerEntity;
import net.minecraft.nbt.NbtCompound;
import java.util.*;

public final class HungerTrace {
    static Map<String,Object> state(ServerPlayerEntity p) {
        var h=p.getHungerManager();var nbt=new NbtCompound();h.writeNbt(nbt);
        return Map.of("food",h.getFoodLevel(),"saturation",h.getSaturationLevel(),"exhaustion",h.getExhaustion(),
            "food_timer",nbt.getInt("foodTickTimer"),"health",p.getHealth(),"held_count",p.getMainHandStack().getCount(),
            "using_item",p.isUsingItem(),"remaining_use_ticks",p.getItemUseTimeLeft());
    }
    static void row(Core c,int index) {
        var expected=state(HungerFixture.reference);var actors=new LinkedHashMap<String,Object>();
        c.actors.all.values().forEach(a->actors.put(a.species,state((HumanPlayer)a.entity)));
        var row=Map.of("case",HungerFixture.names[index],"tick",c.clock.tick,"reference_class",HungerFixture.reference.getClass().getName(),
            "reference",expected,"actors",actors);
        Trace.write("hunger-trace.jsonl",Trace.gson.toJson(row)+"\n",true);
        for(var value:actors.values())if(!expected.equals(value)) {
            Trace.write("hunger-result.json",Trace.gson.toJson(Map.of("status","FAIL","difference",row)),false);
            throw new IllegalStateException("NATIVE_HUNGER_DIFFERENCE");
        }
    }
}
