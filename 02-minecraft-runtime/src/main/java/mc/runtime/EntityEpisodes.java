package mc.runtime;

import java.util.ArrayList;
import net.fabricmc.fabric.api.event.lifecycle.v1.ServerEntityEvents;
import net.minecraft.entity.Entity;
import net.minecraft.entity.player.PlayerEntity;

public final class EntityEpisodes {
    public static void install() {
        ServerEntityEvents.ENTITY_LOAD.register((entity,world)->{
            var c=RuntimeMod.active;
            if(c!=null&&c.ready)accept(c,entity);
        });
    }
    public static void ready(Core c) {
        var entities=new ArrayList<Entity>();
        c.server.getWorlds().forEach(w->w.iterateEntities().forEach(entities::add));
        entities.forEach(e->accept(c,e));
    }
    static void accept(Core c,Entity entity) {
        if(entity instanceof PlayerEntity||entity.isRemoved())return;
        var state=(EpisodeEntity)entity;
        if(state.loadedFromSave()&&!c.terrain.restoring&&!c.episode.equals(state.resetEpisode())) {
            c.events.emit("ADMIN_REMOVE",Events.fields("entity_uuid",entity.getUuidAsString(),
                "reason","STALE_EPISODE","entity_episode",state.resetEpisode(),"soul_drop_count",0));
            entity.discard();return;
        }
        state.resetEpisode(c.episode);
    }
}
