package mc.runtime;

import mc.contracts.WorldPacket;

public final class Clock {
    private final Core core;
    public long tick, target, start;
    public String mode = "FROZEN";
    public boolean accelerated;
    private long startedNanos;
    public WorldPacket pending;
    public final com.google.gson.JsonArray actionResults=new com.google.gson.JsonArray();
    public Clock(Core core) {
        this.core = core;
        core.server.getTickManager().setFrozen(true);
    }
    public boolean permit() { return mode.equals("PLAY") || pending != null && tick < target; }
    public void step(WorldPacket packet, int count) {
        if (pending != null) throw new IllegalArgumentException("BUSY");
        if(!core.stops.completed.isEmpty())throw new IllegalArgumentException("EPISODE_FINISHED");
        startedNanos=System.nanoTime();
        actionResults.asList().clear();
        core.occupancy.beginStep();
        start = tick; target = tick + count; pending = packet; mode = "STEPPING";
        if(accelerated)core.server.getTickManager().startSprint(count);
        else core.server.getTickManager().step(count);
    }
    public void finish() {
        if (pending == null) return;
        String reason=core.stops.reason();
        if (tick < target && reason.isEmpty()) return;
        var request = pending; pending = null; mode = "FROZEN";
        if(core.server.getTickManager().isSprinting())
            ((mc.runtime.mixin.SprintDone)core.server.getTickManager()).completeSprint();
        core.server.getTickManager().stopStepping();
        core.server.getTickManager().setFrozen(true);
        core.actors.clearInputs();
        core.stops.completed=reason;
        var result = core.commands.ok();
        result.addProperty("tick_start", start); result.addProperty("tick_end", tick);
        result.addProperty("actual_ticks", tick - start);
        result.add("action_results",actionResults.deepCopy());
        result.addProperty("simulation_ms",(System.nanoTime()-startedNanos)/1e6);
        result.addProperty("end_reason", reason);
        result.addProperty("terminated", reason.equals("SUCCESS")||reason.equals("ACTOR_DEAD"));
        result.addProperty("truncated", reason.equals("TIME_LIMIT"));
        FrameSignals.send(core,request,result);
        core.commands.reply(request, result);
    }
}
