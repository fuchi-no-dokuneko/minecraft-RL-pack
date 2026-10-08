package mc.runtime;

import com.google.gson.JsonObject;

/** Unexpected mutation failures invalidate the world until recovery. */
final class WorldFault {
    static void quarantine(Core c,String reason,RuntimeException error) {
        c.boundary.incompleteTick=c.clock.pending!=null||c.boundary.simulating;
        c.boundary.fault=reason;c.boundary.failed=true;c.ready=false;c.clock.mode="FROZEN";
        c.clock.pending=null;c.actors.clearInputs();
        c.server.getTickManager().stopStepping();c.server.getTickManager().setFrozen(true);
        c.server.getTickManager().step();
        if(c.savedState!=null){c.savedState.clean=false;c.savedState.markDirty();}
        System.err.println(reason+": world quarantined until restart");error.printStackTrace();
    }
    static JsonObject result(Core c,String code) {
        var state=Events.fields("world_uuid",c.worldId,"incarnation",c.incarnation,
            "episode_id",c.episode,"tick",c.clock.tick,"ready",false,"mode","FROZEN",
            "fault",c.boundary.fault,"state_valid",false);
        return Events.fields("code",code,"reason",c.boundary.fault,"sampling","discard",
            "restart_required",true,"state_valid",false,
            "actual_ticks",c.boundary.incompleteTick?null:Integer.valueOf(0),"observation",state);
    }
}
