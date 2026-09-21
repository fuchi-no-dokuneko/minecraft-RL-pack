package mc.runtime;

import com.google.gson.*;
import mc.content.Content;

public final class TntCannon {
    public static void validate(Core c,ActorState a) {
        if(!a.species.equals("human_r"))throw new IllegalArgumentException("ACTOR_KIND_UNSUPPORTED");
        if(!a.entity.getMainHandStack().isOf(Content.TNT_CANNON))throw new IllegalArgumentException("INSUFFICIENT_RESOURCE");
        if(c.clock.tick<a.skills.tntReady)throw new IllegalArgumentException("COOLDOWN");
    }
    public static void fire(Core c,ActorState a) {
        var shot=new TntShot(c,a);
        TntChunks.load(shot,shot.getPos(),shot.getPos());
        shot.getWorld().spawnEntity(shot);
        a.skills.tntReady=c.clock.tick+c.rules.integer("tnt_cooldown_ticks");
        c.events.emit("TNT_FIRED",shot.json());
    }
    public static JsonArray snapshot(Core c) {
        var out=new JsonArray();c.server.getWorlds().forEach(w->w.iterateEntities().forEach(e->{
            if(e instanceof TntShot shot&&!shot.isRemoved())out.add(shot.json());}));return out;
    }
    public static void advance(Core c) {
        var shots=new java.util.ArrayList<TntShot>();
        c.server.getWorlds().forEach(w->w.iterateEntities().forEach(e->{if(e instanceof TntShot t)shots.add(t);}));
        shots.forEach(TntShot::advance);
    }
}
