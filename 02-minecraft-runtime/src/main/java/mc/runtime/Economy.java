package mc.runtime;

import com.google.gson.*;
import net.minecraft.util.math.BlockPos;
import java.util.*;

public final class Economy {
    final Core core;
    final Map<String,Long> counters=new HashMap<>(),prepared=new HashMap<>();
    final Set<BlockPos> reserved=new HashSet<>();
    final Deque<JsonObject> transactions=new ArrayDeque<>();
    public Economy(Core core){this.core=core;}
    public void reset(){counters.clear();transactions.clear();begin();}
    public void begin(){prepared.clear();prepared.putAll(counters);reserved.clear();}
    public void validate(ActorState actor,JsonObject op) {
        String type=op.get("action_type").getAsString();long index=prepared.getOrDefault(type,0L);
        var random=new Random(core.seed^((long)type.hashCode()<<32)^index*0x9e3779b97f4a7c15L);
        var args=op.getAsJsonObject("args");
        var plan=type.equals("reproduce")?BirthService.prepare(core,actor,args,random,reserved):PurchaseService.prepare(core,actor,args,random);
        op.add("prepared",plan);prepared.put(type,index+1);
    }
    public void commit(){counters.clear();counters.putAll(prepared);}
    public void run(ActorState actor,JsonObject op) {
        var plan=op.getAsJsonObject("prepared");String type=op.get("action_type").getAsString();
        var result=type.equals("reproduce")?BirthService.execute(core,actor,plan):PurchaseService.execute(core,actor,plan);
        result.addProperty("transaction_id",actor.skills.requestId+":"+actor.id);
        result.addProperty("status","COMMITTED");result.addProperty("actor_uuid",actor.id);
        result.add("selected",plan);
        transactions.add(core.events.emit(type.equals("reproduce")?"BIRTH":"PURCHASE",result));
        while(transactions.size()>100)transactions.removeFirst();
    }
    public JsonArray json(){var a=new JsonArray();transactions.forEach(a::add);return a;}
}
