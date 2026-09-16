package mc.runtime;

import com.google.gson.*;
import mc.contracts.WorldPacket;
import java.util.*;

public final class Commands {
    final Core core;
    private final Map<String,JsonObject> results=new LinkedHashMap<>();
    public long sequence;
    public Commands(Core c){core=c;}
    public JsonObject ok() {
        var j=new JsonObject();j.addProperty("code","OK");j.add("observation",core.snapshot());return j;
    }
    public void reply(WorldPacket p,JsonObject result) {
        results.put(p.getIdentity().getRequestId(),result);
        while(results.size()>256)results.remove(results.keySet().iterator().next());
        core.driver.send("result",p.getOperation(),result,p.getIdentity().getRequestId());
    }
    public void accept(WorldPacket p) {
        var id=p.getIdentity().getRequestId();
        if(results.containsKey(id)){reply(p,results.get(id));return;}
        try {
            if(ResetCommand.busy())throw new IllegalArgumentException("BUSY");
            if(p.getIdentity().getCommandSeq()<=sequence)throw new IllegalArgumentException("STALE_REQUEST");
            sequence=p.getIdentity().getCommandSeq();
            if(!p.getIdentity().getWorldUuid().equals(core.worldId)||p.getIdentity().getIncarnation()!=core.incarnation)
                throw new IllegalArgumentException("WORLD_UNAVAILABLE");
            if(!p.getIdentity().getEpisodeId().equals(core.episode))throw new IllegalArgumentException("STALE_EPISODE");
            var args=JsonParser.parseString(p.getBodyJson()).getAsJsonObject().getAsJsonObject("args");
            switch(p.getOperation()) {
                case "GetCapabilities" -> reply(p,Capabilities.read(core));
                case "GetAdvancements" -> reply(p,AdvancementQuery.read(core,args));
                case "GetSpawnConfig","SetSpawnConfig","AddSpawnEffect" -> reply(p,SpawnCommands.run(core,p,args));
                case "GetRegionSnapshot" -> reply(p,core.regions.read(core,args));
                case "ReplaceMaterials" -> reply(p,MaterialReplace.apply(core,args));
                case "GetStorage" -> reply(p,core.storage.pages.read(core,args));
                case "GetOccupancy","DistanceBetween","NearestSpeciesToPoint" -> reply(p,MetricQuery.read(core,p.getOperation(),args));
                case "Observe","GetEvents" -> reply(p,Queries.read(core,p,args));
                case "Step" -> StepCommand.run(core,p,args);
                case "Act" -> reply(p,PlayActions.submit(core,p,args));
                case "SetConfig","SetFeature","SetCamera","GetCameras" -> reply(p,FeatureCommands.apply(core,p.getOperation(),args));
                case "Reset" -> ResetCommand.run(core,p,args);
                default -> { Ownership.apply(core,p.getOperation(),args);reply(p,ok()); }
            }
        } catch(Exception error) {
            var j=Events.fields("code",error instanceof IllegalArgumentException?
                error.getMessage():"CONFIG_INVALID","actual_ticks",0);reply(p,j);
        }
    }
}
