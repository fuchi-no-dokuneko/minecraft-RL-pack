package lab.minecraft;

import lab.minecraft.rpc.Wire;
import java.util.Map;

public final class Dispatch {
    public static Object call(Hub h,String method,Wire.Request r){
        var data=Json.parse(r.getDataJson());
        return switch(method){
            case "Observe" -> r.getActorId().isEmpty()?h.observe():ActorSnapshot.get(h.actor(r.getActorId()));
            case "InitScenario" -> {Scene.init(h,data);yield h.observe();}
            case "SetMode" -> {h.ticks.mode(Json.str(data,"mode","FROZEN"));yield h.observe();}
            case "AcquireControl" -> Control.acquire(h,r);
            case "ReleaseControl" -> Control.release(h,r);
            case "SubmitAction" -> Actions.submit(h,r);
            case "GetRegionSnapshot" -> Region.get(h,data);
            case "Fixture" -> Fixtures.call(h,data);
            case "SetSpawnConfig" -> SpawnRules.set(h,data);
            case "GetSpawnConfig" -> SpawnRules.snapshot(data);
            case "Save" -> {StateStore.save(h);h.server.save(false,true,true);yield Map.of("saved",true);}
            default -> throw new IllegalArgumentException("NOT_IMPLEMENTED:"+method);
        };
    }
}
