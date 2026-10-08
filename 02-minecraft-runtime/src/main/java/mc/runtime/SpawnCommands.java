package mc.runtime;

import com.google.gson.JsonObject;

public final class SpawnCommands {
    public static JsonObject run(Core c,mc.contracts.WorldPacket packet,JsonObject args) {
        String operation=packet.getOperation();
        if(!operation.equals("GetSpawnConfig")) {
            if(c.clock.pending!=null)throw new IllegalArgumentException("BUSY");
            if(args.has("expected_tick")&&args.get("expected_tick").getAsLong()!=c.clock.tick)throw new IllegalArgumentException("TICK_CONFLICT");
            if(operation.equals("SetSpawnConfig"))ModeConfig.apply(c,args.getAsJsonObject("config"));
            else {c.spawns.effects.validate(args);c.boundary.committed=true;c.spawns.effects.add(args,"PROGRAM",packet.getIdentity().getRequestId());}
        }
        var result=c.commands.ok();result.addProperty("applied_tick",c.clock.tick);result.add("spawn",c.spawns.json());return result;
    }
}
