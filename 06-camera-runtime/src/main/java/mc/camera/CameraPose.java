package mc.camera;

import com.google.gson.*;

public final class CameraPose {
    public static JsonObject from(JsonObject fence) {
        var camera=fence.getAsJsonObject("camera");String mode=camera.has("mode")?camera.get("mode").getAsString():"third_person";
        JsonObject target=null;
        for(var item:fence.getAsJsonArray("actors")) {
            var a=item.getAsJsonObject();if(target==null)target=a;
            if(camera.has("actor_uuid")&&a.get("actor_uuid").equals(camera.get("actor_uuid"))){target=a;break;}
        }
        if(mode.equals("fixed")||mode.equals("free"))return camera.has("pose")?camera.getAsJsonObject("pose"):CameraMod.pose;
        var p=target.getAsJsonArray("position");double x=p.get(0).getAsDouble(),y=p.get(1).getAsDouble(),z=p.get(2).getAsDouble();
        double yaw=target.get("yaw").getAsDouble(),pitch=target.get("pitch").getAsDouble();
        double eye=target.get("eye_height").getAsDouble(),lookY=y+1;
        if(mode.equals("first_person"))return pose(x,y+eye,z,yaw,pitch,70);
        if(mode.equals("top_down"))return pose(x,y+20,z,0,90,60);
        double angle=Math.toRadians(yaw),sign=mode.equals("tracking")?1:-1;
        double cx=x-Math.sin(angle)*5*sign,cz=z+Math.cos(angle)*5*sign,cy=y+2.5;
        // The exterior demonstration camera remains inside the world border.
        cx=Math.max(-15.65,Math.min(15.65,cx));cz=Math.max(-15.65,Math.min(15.65,cz));
        double dx=x-cx,dz=z-cz,dy=lookY-cy;
        return pose(cx,cy,cz,Math.toDegrees(Math.atan2(-dx,dz)),
            -Math.toDegrees(Math.atan2(dy,Math.hypot(dx,dz))),55);
    }
    static JsonObject pose(double x,double y,double z,double yaw,double pitch,double fov) {
        var out=new JsonObject();String[] names={"x","y","z","yaw","pitch","fov"};
        double[] values={x,y,z,yaw,pitch,fov};for(int i=0;i<names.length;i++)out.addProperty(names[i],values[i]);return out;
    }
}
