package lab.minecraft;

import com.google.gson.*;
import java.util.*;
import net.minecraft.util.math.BlockPos;

public final class TickTrace {
    private static long start,last=-1;
    private static boolean active;
    private static final Set<JsonObject> seen=Collections.newSetFromMap(new IdentityHashMap<>());
    private static final List<JsonObject> frames=new ArrayList<>();
    public static void reset(){active=false;frames.clear();seen.clear();}
    public static Object begin(Hub h){frames.clear();seen.clear();seen.addAll(h.events);start=h.tick();last=-1;active=true;capture(h);return Map.of("start_tick",start);}
    public static Object result(){active=false;return Map.of("start_tick",start,"frames",frames);}
    public static void capture(Hub h){
        if(!active||h.tick()==last)return;
        if(frames.size()>=2001){active=false;return;}last=h.tick();
        List<JsonObject> circuits=new ArrayList<>();
        for(int z=10;z<=18;z+=2)for(int x=-6;x<=1;x++){
            var p=new BlockPos(x,-60,z);var value=BlockSnapshot.get(h,p);
            value.remove("block_light");value.remove("sky_light");circuits.add(value);
        }
        var value=Json.object(Map.of("relative_tick",h.tick()-start,"tick",h.tick(),"circuits",circuits,
            "projectiles",ProjectileTrace.get(h),"actors",h.actors().stream().map(ActorSnapshot::get).toList(),
            "updates",PendingUpdates.get(h,new BlockPos(-8,-61,9),new BlockPos(4,-54,20)),
            "events",h.events.stream().filter(seen::add).toList()));
        frames.add(value);
    }
}
