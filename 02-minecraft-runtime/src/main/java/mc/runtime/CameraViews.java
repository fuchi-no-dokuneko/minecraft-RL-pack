package mc.runtime;

import com.google.gson.*;
import mc.visual.CameraGeometry;

public final class CameraViews {
    public static JsonObject build(Core c,JsonObject camera) {
        var out=Events.fields("world_uuid",c.worldId,"incarnation",c.incarnation,"episode_id",c.episode,
            "tick",c.clock.tick,"camera_id",camera.get("camera_id"),"camera",camera,"code","OK");
        var actors=new JsonArray();JsonObject target=null;
        if(camera.has("actor_uuid")) {
            var a=c.actors.all.get(camera.get("actor_uuid").getAsString());
            if(a==null){out.addProperty("code","ACTOR_UNKNOWN");return out;}
            target=a.json();
            var death=c.life.deaths.get(a.skills.deathId);
            if(!a.entity.isAlive()&&death!=null)target.add("position",new Gson().toJsonTree(new double[]{death.position.x,death.position.y,death.position.z}));
            for(String k:new String[]{"skills","inventory","player_screen","patrol"})target.remove(k);
            actors.add(target);
        }
        var border=c.server.getOverworld().getWorldBorder();var bounds=new JsonArray();
        for(double n:new double[]{border.getBoundWest(),border.getBoundNorth(),border.getBoundEast(),border.getBoundSouth()})bounds.add(n);
        out.add("actors",actors);out.add("required_chunks",Readiness.chunks());
        out.add("camera_pose",CameraGeometry.resolve(camera,target,bounds));return out;
    }
}
