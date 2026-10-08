package mc.runtime;

import com.google.gson.JsonObject;
import mc.contracts.WorldPacket;

public final class StepCommand {
    public static void run(Core core,WorldPacket p,JsonObject args) {
        if(core.clock.pending!=null||PlayActions.queued!=null)throw new IllegalArgumentException("BUSY");
        if(!core.stops.completed.isEmpty())throw new IllegalArgumentException("EPISODE_FINISHED");
        if(args.get("expected_tick").getAsLong()!=core.clock.tick)throw new IllegalArgumentException("TICK_CONFLICT");
        int n=args.get("n_ticks").getAsInt();
        if(n<1||n>10000)throw new IllegalArgumentException("CONFIG_INVALID");
        var frames=args.getAsJsonArray("actions");Actions.validate(core,frames);FrameSignals.validate(core,args);
        core.boundary.committed=true;
        PlayActions.clear();core.actors.clearInputs();
        Actions.apply(core,frames,p.getIdentity().getRequestId());core.clock.step(p,n);
    }
}
