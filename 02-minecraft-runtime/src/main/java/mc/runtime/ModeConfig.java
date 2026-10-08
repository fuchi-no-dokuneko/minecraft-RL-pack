package mc.runtime;
import com.google.gson.JsonObject;

public final class ModeConfig {
    public static void apply(Core core,JsonObject args) {
        if(core.clock.pending!=null)throw new IllegalArgumentException("BUSY");
        if(args.isEmpty())throw new IllegalArgumentException("CONFIG_INVALID");
        String mode=args.has("mode")?args.get("mode").getAsString():null;
        if(mode!=null&&!java.util.Set.of("FROZEN","PLAY","SPRINT").contains(mode))throw new IllegalArgumentException("CONFIG_INVALID");
        var changes=new JsonObject();
        for(var e:args.entrySet())if(!e.getKey().equals("mode")) {
            if(!java.util.Set.of("hunger_enabled","training_potions_enabled","shared_storage_enabled","global_spawn_rate","world_cap","spawn_regions","enabled_species").contains(e.getKey()))
                throw new IllegalArgumentException(core.baseline.data.has(e.getKey())?"RESET_REQUIRED":"CONFIG_INVALID");
            changes.add(e.getKey(),e.getValue());
        }
        var next=core.rules.with(changes);core.spawns.effects.validateRules(next);
        core.boundary.committed=true;core.rules=next;core.spawns.reload();Hunger.apply(core);
        if(mode!=null){core.clock.accelerated=mode.equals("SPRINT");
            core.clock.mode=mode.equals("SPRINT")?"FROZEN":mode;
            core.server.getTickManager().setFrozen(!mode.equals("PLAY"));}
        StoragePersistence.changed(core.storage);
        core.events.emit("CONFIG_APPLIED",Events.fields("changes",args,"applied_tick",core.clock.tick));
    }
}
