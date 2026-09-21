package mc.runtime;

import java.util.*;

public final class ActorSetup {
    public static void reset(Core c,Map<String,ActorState> all) {
        var previous=new LinkedHashMap<>(all);
        previous.values().forEach(a->{if(a.entity instanceof HumanPlayer p)c.server.getPlayerManager().remove(p);});
        var w=c.server.getOverworld();var remove=new ArrayList<net.minecraft.entity.Entity>();
        c.server.getWorlds().forEach(world->world.iterateEntities().forEach(e->{
            if(!(e instanceof net.minecraft.entity.player.PlayerEntity))remove.add(e);}));
        remove.forEach(net.minecraft.entity.Entity::discard);all.clear();
        var layout=c.initialActors==null?ActorLayout.defaults(c):c.initialActors;
        for(var item:layout) {
            var spec=item.getAsJsonObject();String species=spec.get("species").getAsString();
            String id=UUID.nameUUIDFromBytes((c.worldId+":"+spec.get("key").getAsString()).getBytes()).toString();
            var a=ActorFactory.create(c,id,species,spec.get("x").getAsDouble(),spec.get("z").getAsDouble());
            if(spec.has("yaw"))a.entity.setYaw(spec.get("yaw").getAsFloat());
            if(spec.has("pitch"))a.entity.setPitch(spec.get("pitch").getAsFloat());
            Arrays.fill(a.skills.potions,c.scene.equals("castle_smoke")?0:c.rules.integer("initial_potions"));
            a.skills.refill=c.rules.ticks("refill_minutes");
            a.skills.souls=spec.has("souls")?spec.get("souls").getAsInt():0;
            if(previous.containsKey(id)){a.session=previous.get(id).session;a.source=a.session.isEmpty()?"BUILTIN":"EXTERNAL_WAIT";}
            all.put(id,a);
            if(spec.has("dead")&&spec.get("dead").getAsBoolean())a.entity.damage(w.getDamageSources().genericKill(),Float.MAX_VALUE);
        }
        c.life.capture();SoulBaseline.spawn(c);
    }
}
