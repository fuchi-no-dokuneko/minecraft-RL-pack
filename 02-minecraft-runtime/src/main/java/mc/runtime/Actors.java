package mc.runtime;

import com.google.gson.*;
import net.minecraft.entity.EntityType;
import net.minecraft.entity.mob.WitchEntity;
import java.util.*;

public final class Actors {
    final Core core;
    public final Map<String, ActorState> all = new LinkedHashMap<>();
    public Actors(Core core) { this.core=core; }
    public void reset() {
        var previous=new LinkedHashMap<>(all);
        previous.values().forEach(a->{if(a.entity instanceof HumanPlayer p)core.server.getPlayerManager().remove(p);});
        var world=core.server.getOverworld();
        var remove=new ArrayList<net.minecraft.entity.Entity>();
        world.iterateEntities().forEach(e->{if(!(e instanceof net.minecraft.entity.player.PlayerEntity))remove.add(e);});
        remove.forEach(net.minecraft.entity.Entity::discard);all.clear();
        String[] species=core.scene.equals("gameplay")?
            new String[]{"witch_r","human_r","human_s","skeleton_r","zombie_r","creeper_r"}:new String[]{"witch_r"};
        double[] positions={.5,-3,3,-7,7,10};
        for(int i=0;i<species.length;i++) {
            String id=UUID.nameUUIDFromBytes((core.worldId+":"+species[i]).getBytes()).toString();
            double[] start=core.scene.equals("castle_smoke")?CastleTemplate.start(core.seed):new double[]{positions[i],-14.5};
            var state=ActorFactory.create(core,id,species[i],start[0],start[1]);
            if(previous.containsKey(id)) {state.session=previous.get(id).session;
                state.source=state.session.isEmpty()?"BUILTIN":"EXTERNAL_WAIT";}
            all.put(id,state);
        }
    }
    public ActorState require(String id) {
        var actor=all.get(id);
        if(actor==null) throw new IllegalArgumentException("ACTOR_UNKNOWN");
        return actor;
    }
    public void clearInputs() {
        all.values().forEach(a->{ a.dx=0;a.dz=0;a.entity.forwardSpeed=0;a.entity.sidewaysSpeed=0; });
    }
    public void inputs() {
        for(var a:all.values()) if(a.source.startsWith("EXTERNAL"))input(a);
    }
    public void input(ActorState a) {
            double yaw=Math.toRadians(a.entity.getYaw());
            a.entity.setMovementSpeed((float)a.entity.getAttributeValue(
                net.minecraft.entity.attribute.EntityAttributes.GENERIC_MOVEMENT_SPEED));
            a.entity.forwardSpeed=(float)(-Math.sin(yaw)*a.dx+Math.cos(yaw)*a.dz);
            a.entity.sidewaysSpeed=(float)(Math.cos(yaw)*a.dx+Math.sin(yaw)*a.dz);
    }
    public void simulateHumans() {
        all.values().forEach(a->{if(a.entity instanceof HumanPlayer p)p.simulate();});
    }
    public JsonArray snapshot() {
        var array=new JsonArray();all.values().forEach(a->array.add(a.json()));return array;
    }
}
