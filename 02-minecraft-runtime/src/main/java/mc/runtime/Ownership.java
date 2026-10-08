package mc.runtime;

import com.google.gson.JsonObject;

public final class Ownership {
    public static void apply(Core core,String operation,JsonObject args) {
        if(operation.equals("AcquireEnvironment")||operation.equals("ReleaseEnvironment")) {
            if(core.clock.pending!=null||PlayActions.queued!=null)throw new IllegalArgumentException("BUSY");
            String mode=args.has("mode")?args.get("mode").getAsString():"TRAINING";
            if(operation.equals("AcquireEnvironment")) {
                if(!java.util.Set.of("MANUAL","TRAINING").contains(mode))throw new IllegalArgumentException("CONFIG_INVALID");
                mode=mode.equals("MANUAL")?core.clock.mode:"FROZEN";
            }
            if(!mode.equals("FROZEN")&&!mode.equals("PLAY"))
                throw new IllegalArgumentException("CONFIG_INVALID");
            core.boundary.committed=true;core.clock.mode=mode;
            core.server.getTickManager().setFrozen(!core.clock.mode.equals("PLAY"));return;
        }
        if(!java.util.Set.of("AcquireActor","TransferActor","ReleaseActor").contains(operation))
            throw new IllegalArgumentException("ACTION_UNSUPPORTED");
        var a=core.actors.require(args.get("actor_uuid").getAsString());
        if(!Species.controllable(a.species))throw new IllegalArgumentException("ACTOR_KIND_UNSUPPORTED");
        if(operation.equals("AcquireActor")) {
            if(!a.session.isEmpty())throw new IllegalArgumentException("CONTROL_CONFLICT");
            String session=args.get("actor_session_id").getAsString();core.boundary.committed=true;
            a.session=session;a.source="EXTERNAL_WAIT";
        } else {
            if(!a.session.equals(args.get("actor_session_id").getAsString()))
                throw new IllegalArgumentException("CONTROL_CONFLICT");
            String session=operation.equals("TransferActor")?args.get("next_session_id").getAsString():"";
            String source=operation.equals("TransferActor")?"EXTERNAL_WAIT":args.get("next_mode").getAsString();
            core.boundary.committed=true;a.session=session;a.source=source;
        }
        Actors.clear(a);
        if(a.entity instanceof net.minecraft.entity.mob.MobEntity mob)mob.setAiDisabled(false);
    }
}
