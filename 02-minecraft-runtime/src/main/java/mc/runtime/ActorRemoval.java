package mc.runtime;

public final class ActorRemoval {
    public static void recordReset(Core c) {
        for(var a:c.actors.all.values())c.events.emit("ADMIN_REMOVE",Events.fields(
            "actor_uuid",a.id,"entity_uuid",a.entity.getUuidAsString(),"life_index",a.life,
            "species",a.species,"reason","RESET","soul_drop_count",0));
    }
}
