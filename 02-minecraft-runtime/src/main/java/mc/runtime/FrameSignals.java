package mc.runtime;

import com.google.gson.*;
import mc.visual.FencePayload;
import mc.visual.ViewPayload;
import net.fabricmc.fabric.api.networking.v1.*;
import java.util.*;

public final class FrameSignals {
    public static void install(){
        PayloadTypeRegistry.playS2C().register(FencePayload.ID,FencePayload.CODEC);
        PayloadTypeRegistry.playS2C().register(ViewPayload.ID,ViewPayload.CODEC);
    }
    public static void validate(Core c,JsonObject args) {
        if(!args.has("observation"))return;
        var o=args.getAsJsonObject("observation");if(!o.has("rgb")||!o.get("rgb").getAsBoolean())return;
        c.cameras.resolve(o);
    }
    static void bad(){throw new IllegalArgumentException("CONFIG_INVALID");}
    public static void send(Core c,mc.contracts.WorldPacket request,JsonObject result) {
        var args=JsonParser.parseString(request.getBodyJson()).getAsJsonObject().getAsJsonObject("args");
        ObservationContract.check(result,args);
        if(!result.get("code").getAsString().equals("OK"))return;
        if(!args.has("observation"))return;
        var wanted=args.getAsJsonObject("observation");if(!wanted.has("rgb")||!wanted.get("rgb").getAsBoolean())return;
        var camera=c.cameras.resolve(wanted);
        var view=CameraViews.build(c,camera);var world=CameraWorld.resolve(c,camera);
        if(!view.get("code").getAsString().equals("OK"))return;
        var s=result.getAsJsonObject("observation");
        var fence=Events.fields("world_uuid",c.worldId,"incarnation",c.incarnation,"episode_id",c.episode,
            "tick",c.clock.tick,"snapshot_id",s.get("snapshot_id"),"frame_id",UUID.randomUUID().toString(),
            "camera_id",camera.get("camera_id"),"resource_pack_id",camera.has("resource_pack_id")?camera.get("resource_pack_id").getAsString():"vanilla");
        fence.add("dimension_id",view.get("dimension_id"));result.add("frame_fence",fence.deepCopy());
        fence.add("camera",camera);fence.add("actors",CameraWorld.actors(c,world));
        for(String key:List.of("render_state","vehicles","riders","soul_orbs","tnt_entities","camera_pose","required_chunks","equipment_actors"))fence.add(key,view.get(key));
        var audience=new ArrayList<net.minecraft.server.network.ServerPlayerEntity>();
        for(var player:c.server.getPlayerManager().getPlayerList())
            if(CameraAudience.accepts(player,camera)&&ServerPlayNetworking.canSend(player,FencePayload.ID)) {
                CameraAudience.move(player,world,view.getAsJsonObject("camera_pose"));audience.add(player);
            }
        fence.add("chunk_updates",FrameChunks.flush(c,world,view.getAsJsonArray("required_chunks"),audience));
        for(var player:audience)ServerPlayNetworking.send(player,new FencePayload(fence.toString()));
    }
}
