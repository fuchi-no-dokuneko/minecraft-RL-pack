package mc.runtime;

import com.google.gson.*;
import mc.visual.ViewPayload;
import net.fabricmc.fabric.api.networking.v1.*;
import java.util.*;

public final class CameraService {
    final Core core;
    final Map<String,JsonObject> cameras=new LinkedHashMap<>();
    String episode="";long lastTick=-1,sequence;int viewers=-1;
    public CameraService(Core core){this.core=core;}
    public JsonObject configure(JsonObject args) {
        var camera=CameraConfig.read(core,args);String id=camera.get("camera_id").getAsString();
        cameras.put(id,camera);lastTick=-1;
        return Events.fields("code","OK","applied_tick",core.clock.tick,"view",CameraViews.build(core,camera));
    }
    public JsonObject read() {
        if(!Capabilities.full())throw new IllegalArgumentException("FEATURE_DISABLED");
        var views=new JsonArray();cameras.values().forEach(v->views.add(CameraViews.build(core,v)));
        return Events.fields("code","OK","tick",core.clock.tick,"cameras",views);
    }
    public JsonObject resolve(JsonObject requested) {
        String id=requested.get("camera_id").getAsString();
        var merged=cameras.containsKey(id)?cameras.get(id).deepCopy():new JsonObject();
        requested.entrySet().forEach(e->merged.add(e.getKey(),e.getValue()));
        return CameraConfig.read(core,merged);
    }
    public void tick() {
        if(!core.ready||!Capabilities.full())return;
        if(cameras.isEmpty())configure(Events.fields("camera_id","uat","mode","fixed",
            "pose",Events.fields("x",.5,"y",69,"z",-15.5,"yaw",0,"pitch",45,"fov",65)));
        var players=core.server.getPlayerManager().getPlayerList().stream().filter(p->
            p.getCommandTags().contains("mc_observer")&&ServerPlayNetworking.canSend(p,ViewPayload.ID)).toList();
        boolean force=lastTick<0||!episode.equals(core.episode)||viewers!=players.size();
        if(!force&&lastTick==core.clock.tick)return;
        lastTick=core.clock.tick;episode=core.episode;viewers=players.size();
        boolean pending=false;
        for(var config:cameras.values()) {
            if(!force&&lastTick%config.get("sample_interval_ticks").getAsInt()!=0)continue;
            var view=CameraViews.build(core,config);view.addProperty("view_seq",++sequence);
            String code=view.get("code").getAsString();boolean ready=code.equals("OK");
            pending|=code.equals("OBSERVATION_UNAVAILABLE");
            for(var player:players)if(CameraAudience.accepts(player,config)) {
                if(ready)CameraAudience.move(player,CameraWorld.resolve(core,config),view.getAsJsonObject("camera_pose"));
                ServerPlayNetworking.send(player,new ViewPayload(view.toString()));
            }
        }
        if(pending)lastTick=-1;
    }
}
