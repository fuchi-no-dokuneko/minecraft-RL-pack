package mc.runtime;

import com.google.gson.*;

public final class SoulViews {
    public static void attach(Core c,JsonObject view) {
        var out=new JsonArray();
        for(var orb:c.souls.ground)if(!orb.isRemoved()&&orb.count>0&&
            orb.getWorld().getRegistryKey().getValue().toString().equals(view.get("dimension_id").getAsString())) {
            var row=VehicleViews.pose(orb);row.addProperty("soul_count",orb.count);out.add(row);
        }
        view.add("soul_orbs",out);
    }
}
