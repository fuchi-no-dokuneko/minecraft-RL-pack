package mc.camera;

import com.google.gson.*;
import net.minecraft.client.MinecraftClient;
import net.minecraft.entity.Entity;
import java.util.*;

public final class VehicleReplica {
    static Entity find(MinecraftClient c,JsonObject v) {
        var e=c.world.getEntityById(v.get("entity_id").getAsInt());
        return e!=null&&e.getUuidAsString().equals(v.get("entity_uuid").getAsString())?e:null;
    }
    public static boolean apply(MinecraftClient c,JsonObject view) {
        if(!view.has("vehicles"))return true;
        var vehicles=new HashMap<String,Entity>();
        for(var value:view.getAsJsonArray("vehicles")) {
            var v=value.getAsJsonObject();var e=find(c,v);if(e==null)return false;
            ReplicaPose.apply(e,v);BoatReplica.apply(e,v);vehicles.put(e.getUuidAsString(),e);
        }
        for(var value:view.getAsJsonArray("riders")) {
            var v=value.getAsJsonObject();var e=find(c,v);if(e==null)return false;
            String id=v.get("vehicle_uuid").getAsString();
            if(id.isEmpty()){if(e.hasVehicle())e.stopRiding();continue;}
            var vehicle=vehicles.get(id);if(vehicle==null)return false;
            if(e.getVehicle()!=vehicle&&!e.startRiding(vehicle,true))return false;
        }
        return true;
    }
    public static JsonArray read(MinecraftClient c,JsonObject view) {
        var out=new JsonArray();if(!view.has("vehicles"))return out;
        var all=new JsonArray();all.addAll(view.getAsJsonArray("vehicles"));all.addAll(view.getAsJsonArray("riders"));
        for(var value:all) {
            var e=find(c,value.getAsJsonObject());if(e==null)continue;
            var row=new JsonObject();row.addProperty("entity_uuid",e.getUuidAsString());
            row.add("position",new Gson().toJsonTree(new double[]{e.getX(),e.getY(),e.getZ()}));
            row.addProperty("vehicle_uuid",e.hasVehicle()?e.getVehicle().getUuidAsString():"");out.add(row);
        }
        return out;
    }
}
