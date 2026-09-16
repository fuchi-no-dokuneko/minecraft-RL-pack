package mc.runtime;

import com.google.gson.*;
import mc.contracts.WorldPacket;
import java.util.*;

public final class Commands {
    final Core core;
    private final Map<String,JsonObject> results=new LinkedHashMap<>();
    public long sequence;
    public Commands(Core core) { this.core=core; }
    public JsonObject ok() {
        var j=new JsonObject();j.addProperty("code","OK");j.add("observation",core.snapshot());return j;
    }
    public void reply(WorldPacket p,JsonObject result) {
        results.put(p.getIdentity().getRequestId(),result);
        while(results.size()>256)results.remove(results.keySet().iterator().next());
        core.driver.send("result",p.getOperation(),result,p.getIdentity().getRequestId());
    }
    public void accept(WorldPacket p) {
        String id=p.getIdentity().getRequestId();
        if(results.containsKey(id)){reply(p,results.get(id));return;}
        try {
            if(p.getIdentity().getCommandSeq()<=sequence)throw new IllegalArgumentException("STALE_REQUEST");
            sequence=p.getIdentity().getCommandSeq();
            if(!p.getIdentity().getWorldUuid().equals(core.worldId)||p.getIdentity().getIncarnation()!=core.incarnation)
                throw new IllegalArgumentException("WORLD_UNAVAILABLE");
            if(!p.getIdentity().getEpisodeId().equals(core.episode))throw new IllegalArgumentException("STALE_EPISODE");
            var args=JsonParser.parseString(p.getBodyJson()).getAsJsonObject().getAsJsonObject("args");
            switch(p.getOperation()) {
                case "GetOccupancy","DistanceBetween","NearestSpeciesToPoint" -> reply(p,MetricQuery.read(core,p.getOperation(),args));
                case "Observe","GetEvents" -> reply(p,Queries.read(core,p,args));
                case "Step" -> step(p,args);
                case "SetConfig" -> {ModeConfig.apply(core,args);reply(p,ok());}
                case "Reset" -> {Reset.apply(core,args);reply(p,ok());}
                default -> { Ownership.apply(core,p.getOperation(),args);reply(p,ok()); }
            }
        } catch(Exception error) {
            var j=new JsonObject();j.addProperty("code",error instanceof IllegalArgumentException?
                error.getMessage():"CONFIG_INVALID");j.addProperty("actual_ticks",0);reply(p,j);
        }
    }
    private void step(WorldPacket p,JsonObject args) {
        if(core.clock.pending!=null)throw new IllegalArgumentException("BUSY");
        if(!core.stops.completed.isEmpty())throw new IllegalArgumentException("EPISODE_FINISHED");
        if(args.get("expected_tick").getAsLong()!=core.clock.tick)throw new IllegalArgumentException("TICK_CONFLICT");
        int n=args.get("n_ticks").getAsInt();
        if(n<1||n>10000)throw new IllegalArgumentException("CONFIG_INVALID");
        var frames=args.getAsJsonArray("actions");Actions.validate(core,frames);FrameSignals.validate(core,args);
        Actions.apply(core,frames,p.getIdentity().getRequestId());core.clock.step(p,n);
    }
}
