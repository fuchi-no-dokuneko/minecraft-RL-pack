package mc.runtime;

import com.google.gson.JsonObject;
import net.minecraft.util.math.Vec3d;

public final class TntCheckpoint {
    public static JsonObject write(TntShot t) {
        var out=t.json();out.add("origin",t.origin);
        out.add("direction",StateJson.GSON.toJsonTree(new double[]{t.direction.x,t.direction.y,t.direction.z}));return out;
    }
    public static TntShot read(Core c,String actor,JsonObject data) {
        var world=Dimensions.world(c,data.has("dimension_id")?data.get("dimension_id").getAsString():Dimensions.OVERWORLD);
        var t=new TntShot(c,c.actors.require(actor),world);t.requestId=data.get("request_id").getAsString();
        t.weapon=data.getAsJsonObject("weapon");t.origin=data.getAsJsonObject("origin");
        var p=data.getAsJsonArray("direction");t.direction=new Vec3d(p.get(0).getAsDouble(),p.get(1).getAsDouble(),p.get(2).getAsDouble());
        t.speed=data.get("speed").getAsDouble();t.travelled=data.get("travelled").getAsDouble();return t;
    }
}
