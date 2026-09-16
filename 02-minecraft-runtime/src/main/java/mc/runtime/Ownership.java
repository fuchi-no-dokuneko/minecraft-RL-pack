package mc.runtime;

import com.google.gson.JsonObject;

public final class Ownership {
    public static void apply(Core core,String operation,JsonObject args) {
        if(operation.equals("AcquireEnvironment")||operation.equals("ReleaseEnvironment")) {
            if(core.clock.pending!=null)throw new IllegalArgumentException("BUSY");
            core.clock.mode=operation.equals("ReleaseEnvironment")&&args.has("mode")?
                args.get("mode").getAsString():"FROZEN";
            if(!core.clock.mode.equals("FROZEN")&&!core.clock.mode.equals("PLAY"))
                throw new IllegalArgumentException("CONFIG_INVALID");
            core.server.getTickManager().setFrozen(!core.clock.mode.equals("PLAY"));return;
        }
        if(!java.util.Set.of("AcquireActor","TransferActor","ReleaseActor").contains(operation))
            throw new IllegalArgumentException("ACTION_UNSUPPORTED");
        var a=core.actors.require(args.get("actor_uuid").getAsString());
        if(!Species.controllable(a.species))throw new IllegalArgumentException("ACTOR_KIND_UNSUPPORTED");
        if(operation.equals("AcquireActor")) {
            if(!a.session.isEmpty())throw new IllegalArgumentException("CONTROL_CONFLICT");
            a.session=args.get("actor_session_id").getAsString();a.source="EXTERNAL_WAIT";
        } else {
            if(!a.session.equals(args.get("actor_session_id").getAsString()))
                throw new IllegalArgumentException("CONTROL_CONFLICT");
            a.session=operation.equals("TransferActor")?args.get("next_session_id").getAsString():"";
            a.source=operation.equals("TransferActor")?"EXTERNAL_WAIT":args.get("next_mode").getAsString();
        }
        a.dx=0;a.dz=0;a.jump=false;a.sprint=false;a.sneak=false;a.skills.operation=null;
        a.entity.forwardSpeed=0;a.entity.sidewaysSpeed=0;a.entity.setJumping(false);
        if(a.entity instanceof net.minecraft.entity.mob.MobEntity mob)mob.setAiDisabled(false);
    }
}
