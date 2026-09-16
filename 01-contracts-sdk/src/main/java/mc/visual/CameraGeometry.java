package mc.visual;

import com.google.gson.*;

public final class CameraGeometry {
    public static JsonObject resolve(JsonObject camera,JsonObject target,JsonArray bounds) {
        String mode=camera.get("mode").getAsString();
        if(mode.equals("fixed")||mode.equals("free"))return camera.getAsJsonObject("pose").deepCopy();
        var p=target.getAsJsonArray("position");double x=p.get(0).getAsDouble(),y=p.get(1).getAsDouble(),z=p.get(2).getAsDouble();
        double yaw=target.get("yaw").getAsDouble(),pitch=target.get("pitch").getAsDouble();
        double fov=camera.has("fov")?camera.get("fov").getAsDouble():mode.equals("first_person")?70:55;
        if(mode.equals("first_person"))return pose(x,y+target.get("eye_height").getAsDouble(),z,yaw,pitch,fov);
        if(mode.equals("top_down"))return pose(x,y+20,z,0,90,fov);
        double angle=Math.toRadians(yaw),sign=mode.equals("tracking")?1:-1;
        double cx=x-Math.sin(angle)*5*sign,cz=z+Math.cos(angle)*5*sign,cy=y+2.5;
        if(camera.has("offset")) {
            var o=camera.getAsJsonArray("offset");cx=x+o.get(0).getAsDouble();cy=y+o.get(1).getAsDouble();cz=z+o.get(2).getAsDouble();
        }
        if(bounds!=null) {
            cx=Math.max(bounds.get(0).getAsDouble()+.35,Math.min(bounds.get(2).getAsDouble()-.35,cx));
            cz=Math.max(bounds.get(1).getAsDouble()+.35,Math.min(bounds.get(3).getAsDouble()-.35,cz));
        }
        double dx=x-cx,dz=z-cz,dy=y+1-cy;
        return pose(cx,cy,cz,Math.toDegrees(Math.atan2(-dx,dz)),
            -Math.toDegrees(Math.atan2(dy,Math.hypot(dx,dz))),fov);
    }
    public static JsonObject pose(double x,double y,double z,double yaw,double pitch,double fov) {
        var out=new JsonObject();String[] names={"x","y","z","yaw","pitch","fov"};
        double[] values={x,y,z,yaw,pitch,fov};
        for(int i=0;i<names.length;i++)out.addProperty(names[i],values[i]);return out;
    }
}
