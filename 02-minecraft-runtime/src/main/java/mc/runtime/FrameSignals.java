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
        if(!args.has("observation"))return;
        var wanted=args.getAsJsonObject("observation");if(!wanted.has("rgb")||!wanted.get("rgb").getAsBoolean())return;
        var camera=c.cameras.resolve(wanted);
        var s=result.getAsJsonObject("observation");
        var fence=Events.fields("world_uuid",c.worldId,"incarnation",c.incarnation,"episode_id",c.episode,
            "tick",c.clock.tick,"snapshot_id",s.get("snapshot_id"),"frame_id",UUID.randomUUID().toString(),
            "camera_id",camera.get("camera_id"),"resource_pack_id",camera.has("resource_pack_id")?camera.get("resource_pack_id").getAsString():"vanilla");
        result.add("frame_fence",fence.deepCopy());fence.add("camera",camera);fence.add("actors",s.get("actors"));
        fence.add("render_state",s.get("render_state"));
        VehicleViews.attach(c,fence);
        SoulViews.attach(c,fence);
        TntViews.attach(c,fence);
        fence.add("camera_pose",CameraViews.build(c,camera).get("camera_pose"));
        fence.add("required_chunks",Readiness.chunks());
        FrameChunks.flush(c);
        for(var player:c.server.getPlayerManager().getPlayerList())
            if(player.getCommandTags().contains("mc_observer")&&ServerPlayNetworking.canSend(player,FencePayload.ID))
            {
                ServerPlayNetworking.send(player,new FencePayload(fence.toString()));
            }
    }
}
