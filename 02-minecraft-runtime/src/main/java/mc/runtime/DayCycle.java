package mc.runtime;

public final class DayCycle {
    final Core core;
    public String phase="DAY";
    public long elapsed;
    public int night,stage;
    public DayCycle(Core core){this.core=core;}
    public void reset(){phase="DAY";elapsed=0;night=0;stage=0;sky();}
    public void tick() {
        elapsed++;
        if(elapsed>=duration()) {
            phase=phase.equals("DAY")?"NIGHT":"DAY";
            elapsed=0;if(phase.equals("NIGHT"))night++;
            core.events.emit("PHASE_CHANGED",Events.fields("phase",phase,"night_index",night));
        }
        int next=phase.equals("NIGHT")?(int)(elapsed/18000):0;
        if(next!=stage) {
            stage=next;core.actors.all.values().forEach(a->NightBonus.apply(core,a));
            core.events.emit("NIGHT_STAGE",Events.fields("stage",stage));
        }
        sky();
    }
    long duration() {
        if(phase.equals("DAY"))return core.rules.ticks("day_minutes");
        var list=core.rules.data.getAsJsonArray("night_minutes");
        return (long)(list.get(Math.min(night-1,list.size()-1)).getAsDouble()*1200);
    }
    void sky(){core.server.getOverworld().setTimeOfDay((phase.equals("DAY")?0:12000)+elapsed*12000/duration());}
    public com.google.gson.JsonObject json(){return Events.fields("phase",phase,"phase_elapsed_ticks",elapsed,
        "night_index",night,"night_stage",stage,"elapsed_tick",core.clock.tick);}
}
