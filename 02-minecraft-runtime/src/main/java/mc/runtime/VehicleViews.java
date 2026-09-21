package mc.runtime;

import com.google.gson.*;
import net.minecraft.entity.Entity;
import java.util.*;

public final class VehicleViews {
    public static void attach(Core c,JsonObject view) {
        var vehicles=new JsonArray();var riders=new JsonArray();var seen=new HashSet<Integer>();
        for(var a:c.actors.all.values())if(a.entity.isAlive()&&
            a.entity.getWorld().getRegistryKey().getValue().toString().equals(view.get("dimension_id").getAsString())) {
            Entity e=a.entity;
            riders.add(Events.fields("entity_id",e.getId(),"entity_uuid",e.getUuidAsString(),
                "vehicle_uuid",e.hasVehicle()?e.getVehicle().getUuidAsString():""));
            while(e.hasVehicle()) {
                e=e.getVehicle();if(!seen.add(e.getId()))break;
                vehicles.add(pose(e));
            }
        }
        view.add("vehicles",vehicles);view.add("riders",riders);
    }
    static JsonObject pose(Entity e) {
        var pose=Events.fields("entity_id",e.getId(),"entity_uuid",e.getUuidAsString(),"entity_age",e.age,
            "position",new double[]{e.getX(),e.getY(),e.getZ()},"yaw",e.getYaw(),"pitch",e.getPitch());
        if(e instanceof net.minecraft.entity.vehicle.BoatEntity boat)pose.add("boat_animation",BoatVisual.read(boat));
        return pose;
    }
}
