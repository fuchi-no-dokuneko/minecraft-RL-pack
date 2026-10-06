package mc.runtime;

import com.google.gson.*;
import mc.visual.CameraGeometry;

public final class CameraViews {
    public static JsonObject build(Core c,JsonObject camera) {
        var out=Events.fields("world_uuid",c.worldId,"incarnation",c.incarnation,"episode_id",c.episode,
            "tick",c.clock.tick,"camera_id",camera.get("camera_id"),"camera",camera,"code","OK");
        JsonObject target=null;
        if(camera.has("actor_uuid")) {
            var a=c.actors.all.get(camera.get("actor_uuid").getAsString());
            if(a==null){out.addProperty("code","ACTOR_UNKNOWN");return out;}
            target=a.json();
            var death=c.life.deaths.get(a.skills.deathId);
            if(!a.entity.isAlive()&&death!=null)target.add("position",new Gson().toJsonTree(new double[]{death.position.x,death.position.y,death.position.z}));
        }
        var world=CameraWorld.resolve(c,camera);
        out.addProperty("dimension_id",world.getRegistryKey().getValue().toString());
        var border=world.getWorldBorder();var bounds=new JsonArray();
        for(double n:new double[]{border.getBoundWest(),border.getBoundNorth(),border.getBoundEast(),border.getBoundSouth()})bounds.add(n);
        var pose=CameraGeometry.resolve(camera,target,bounds);var chunks=CameraWorld.chunks(c,world,pose);
        var actors=CameraWorld.actors(c,world);
        for(var item:actors)for(String key:new String[]{"skills","inventory","player_screen","patrol"})
            item.getAsJsonObject().remove(key);
        out.add("actors",actors);out.add("required_chunks",chunks);
        if(!CameraWorld.ready(world,chunks))out.addProperty("code","OBSERVATION_UNAVAILABLE");
        var appearance=new JsonArray();
        for(var a:c.actors.all.values())if(a.entity instanceof HumanPlayer&&a.entity.getWorld()==world)
            appearance.add(Events.fields("actor_uuid",a.id,"entity_uuid",a.entity.getUuidAsString(),
                "entity_id",a.entity.getId(),"entity_age",a.entity.age,"species",a.species,
                "limb_animation",ActorAnimation.read(a.entity)));
        out.add("appearance_actors",appearance);
        out.add("equipment_actors",CameraEquipment.read(c,world));
        out.add("render_state",RenderState.read(world));
        VehicleViews.attach(c,out);
        SoulViews.attach(c,out);
        TntViews.attach(c,out);
        out.add("camera_pose",pose);return out;
    }
}
