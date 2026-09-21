package mc.runtime;

import com.google.gson.*;
import net.minecraft.entity.TntEntity;

public final class TntViews {
    public static void attach(Core c,JsonObject view) {
        var out=new JsonArray();
        for(var e:Dimensions.world(c,view.get("dimension_id").getAsString()).iterateEntities())
            if(e instanceof TntEntity tnt&&!e.isRemoved()) {
                var row=VehicleViews.pose(e);row.addProperty("fuse",tnt.getFuse());out.add(row);
            }
        view.add("tnt_entities",out);
    }
}
