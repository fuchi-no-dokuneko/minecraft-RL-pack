package mc.runtime;

import com.google.gson.*;
import java.util.*;

public final class ModuleRecords {
    public static void add(Core c,JsonObject snapshot,JsonArray rows) {
        var state=snapshot.deepCopy();
        state.addProperty("episode_seed",c.seed);state.addProperty("event_cursor",c.events.sequence);
        state.add("spawn_credit",StateJson.GSON.toJsonTree(c.spawns.credit));
        state.add("economy_counters",StateJson.GSON.toJsonTree(c.economy.counters));
        state.add("occupancy_state",c.occupancy.state().deepCopy());
        state.add("camera_config",StateJson.GSON.toJsonTree(c.cameras.cameras));
        var random=new JsonObject();new TreeMap<>(c.randoms.streams).forEach((k,v)->random.addProperty(k,v.state));
        state.add("random_streams",random);
        rows.add(Events.fields("kind","module_state","scope","world","state",state));
        c.storage.stock.json(c).forEach(item->rows.add(Events.fields("kind","shared_storage_item",
            "shared_storage_id",c.worldId+":shared","stack",item)));
        var definitions=new ArrayList<>(c.server.getAdvancementLoader().getAdvancements());
        definitions.sort(Comparator.comparing(e->e.id().toString()));
        c.actors.all.values().stream().sorted(Comparator.comparing(a->a.id)).forEach(a->{
            rows.add(Events.fields("kind","actor_control","actor_uuid",a.id,"input",Events.fields(
                "world_dx",a.dx,"world_dz",a.dz,"jump",a.jump,"sprint",a.sprint,"sneak",a.sneak),
                "operation",a.skills.operation,"request_id",a.skills.requestId));
            if(a.entity instanceof HumanPlayer p)for(var entry:definitions)
                rows.add(Events.fields("kind","advancement","actor_uuid",a.id,"progress",a.achievements.read(p,entry)));
        });
    }
}
