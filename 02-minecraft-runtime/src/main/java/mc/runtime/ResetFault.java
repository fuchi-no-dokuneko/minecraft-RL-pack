package mc.runtime;

import com.google.gson.JsonObject;

/** A partially applied Reset cannot serve observations or accept mutations. */
final class ResetFault {
    static void quarantine(Core c,RuntimeException error) {
        c.boundary.failed=true;c.ready=false;c.clock.mode="FROZEN";
        c.server.getTickManager().stopStepping();c.server.getTickManager().setFrozen(true);
        if(c.savedState!=null){c.savedState.clean=false;c.savedState.markDirty();}
        System.err.println("RESET_FAILED: world quarantined until restart");error.printStackTrace();
    }
    static JsonObject result(Core c,String code) {
        var state=Events.fields("world_uuid",c.worldId,"incarnation",c.incarnation,
            "episode_id",c.episode,"tick",c.clock.tick,"ready",false,"mode","FROZEN",
            "fault","RESET_FAILED","state_valid",false);
        return Events.fields("code",code,"reason","RESET_FAILED","sampling","discard",
            "restart_required",true,"state_valid",false,"actual_ticks",0,"observation",state);
    }
}
