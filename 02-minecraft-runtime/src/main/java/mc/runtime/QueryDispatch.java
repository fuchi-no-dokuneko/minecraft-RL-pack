package mc.runtime;

import com.google.gson.JsonObject;
import mc.contracts.WorldPacket;

public final class QueryDispatch {
    public static JsonObject read(Core c,WorldPacket p,JsonObject args) {
        return switch(p.getOperation()) {
            case "GetDamageLedger" -> DamageQuery.read(c,args);
            case "GetCapabilities" -> Capabilities.read(c);
            case "GetAdvancements" -> AdvancementQuery.read(c,args);
            case "GetSpawnConfig" -> SpawnCommands.run(c,p,args);
            case "GetRegionSnapshot" -> c.regions.read(c,args);
            case "GetStorage" -> c.storage.pages.read(c,args);
            case "GetOccupancy","DistanceBetween","NearestSpeciesToPoint" -> MetricQuery.read(c,p.getOperation(),args);
            case "Observe","GetEvents" -> Queries.read(c,p,args);
            case "GetCameras" -> c.cameras.read();
            default -> null;
        };
    }
}
