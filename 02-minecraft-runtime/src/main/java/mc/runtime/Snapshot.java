package mc.runtime;

import com.google.gson.*;
import java.util.*;

public final class Snapshot {
    public static JsonObject build(Core c) {
        var s=Events.fields("world_uuid",c.worldId,"incarnation",c.incarnation,"episode_id",c.episode,
            "tick",c.clock.tick,"snapshot_id",UUID.randomUUID().toString(),"ready",c.ready&&!ResetCommand.busy(),"mode",c.clock.mode,
            "required_chunks",Readiness.chunks(),"ready_chunks",ChunkStatus.ready(c),"actors",c.actors.snapshot(),
            "visited_cells",c.metrics.visited(),"castle_blocks",Scene.structure.size(),"day_cycle",c.cycle.json(),
            "effective_config",c.rules.data,"ground_souls",c.souls.groundTotal(),"damage_ledger",c.damage.json());
        s.addProperty("command_seq",c.commands.sequence);
        s.add("chunk_loading",ChunkStatus.read(c));
        s.add("simulation_settings",SimulationSettings.read(c));
        s.addProperty("load_kind",c.loadKind);
        s.addProperty("scene",c.scene);s.add("task_definition",TaskConfig.view(c));
        s.add("castle_template",TemplateView.read(c));
        s.add("render_state",RenderState.read(c));
        s.add("weather",SceneWeather.read(c.server.getOverworld()));
        s.add("modules",Capabilities.modules());s.add("capabilities",Capabilities.available(c,true));
        s.addProperty("composition",Capabilities.full()?"full":"control");
        s.add("transactions",c.economy.json());
        s.add("economy_stations",EconomyStations.view(c));
        s.add("shared_storage",c.storage.summary());
        s.add("tnt_projectiles",TntCannon.snapshot(c));
        s.add("spawn",c.spawns.json());
        var dead=new JsonArray();c.life.deaths.values().forEach(d->dead.add(d.json()));s.add("deaths",dead);
        var coverage=new JsonObject();
        for(String f:List.of("actor_pose_health_identity","potion_inventory","death_records","day_cycle"))coverage.addProperty(f,"COMPLETE");
        for(String f:List.of("blocks","inventories","redstone","scheduled_updates","light","persistence"))coverage.addProperty(f,"PENDING");
        var occupancy=c.occupancy.state();
        s.add("occupancy",OccupancyView.read(occupancy,Region.score()));
        coverage.addProperty("occupancy","COMPLETE");
        s.add("coverage",coverage);c.snapshots.put(s,occupancy);return s;
    }
}
