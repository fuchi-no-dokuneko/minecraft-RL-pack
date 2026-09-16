package lab.minecraft;

import com.google.gson.*;
import net.minecraft.server.MinecraftServer;
import net.minecraft.server.world.ServerWorld;
import java.util.*;

public final class Hub {
    public static Hub active;
    public final MinecraftServer server;
    public final TickControl ticks;
    public String episode="uninitialized";
    public final ArrayDeque<JsonObject> events=new ArrayDeque<>();
    public final ArrayDeque<QueuedAction> actions=new ArrayDeque<>();
    public final Map<String,JsonObject> deaths=new LinkedHashMap<>();
    public long seed=712367;
    public int birthSlots=-1;
    public Hub(MinecraftServer server){
        this.server=server;ticks=new TickControl(this);active=this;
        StateStore.load(this);
    }
    public ServerWorld world(){return server.getOverworld();}
    public long tick(){return world().getTime();}
    public List<Actor> actors(){
        List<Actor> result=new ArrayList<>();
        for(var entity:world().iterateEntities())if(entity instanceof Actor a && a.isAlive())result.add(a);
        result.sort(Comparator.comparing(a->a.data.actor_id));return result;
    }
    public Actor actor(String id){return actors().stream().filter(a->a.data.actor_id.equals(id)).findFirst().orElseThrow(()->new IllegalArgumentException("UNKNOWN_ACTOR"));}
    public void event(String type,Object details){
        JsonObject event=Json.object(Map.of("tick",tick(),"type",type,"details",details));
        events.add(event);while(events.size()>300)events.remove();
    }
    public JsonObject observe(){
        return Json.object(Map.of("episode_id",episode,"tick",tick(),"mode",ticks.mode,
            "actors",actors().stream().map(ActorSnapshot::get).toList(),"events",events));
    }
}
