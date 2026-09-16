package mc.runtime;

import com.google.gson.*;
import mc.visual.FencePayload;
import net.fabricmc.fabric.api.networking.v1.*;
import java.util.*;

public final class FrameSignals {
    public static void install(){PayloadTypeRegistry.playS2C().register(FencePayload.ID,FencePayload.CODEC);}
    public static void validate(Core c,JsonObject args) {
        if(!args.has("observation"))return;
        var o=args.getAsJsonObject("observation");if(!o.has("rgb")||!o.get("rgb").getAsBoolean())return;
        if(!Capabilities.full())throw new IllegalArgumentException("FEATURE_DISABLED");
        if(!o.has("camera_id")||!o.get("camera_id").getAsString().matches("[a-z0-9_-]{1,32}"))bad();
        if(o.has("actor_uuid"))c.actors.require(o.get("actor_uuid").getAsString());
        if(o.has("mode")&&!Set.of("fixed","first_person","third_person","tracking","top_down","free").contains(o.get("mode").getAsString()))bad();
    }
    static void bad(){throw new IllegalArgumentException("CONFIG_INVALID");}
    public static void send(Core c,mc.contracts.WorldPacket request,JsonObject result) {
        var args=JsonParser.parseString(request.getBodyJson()).getAsJsonObject().getAsJsonObject("args");
        if(!args.has("observation"))return;
        var camera=args.getAsJsonObject("observation");if(!camera.has("rgb")||!camera.get("rgb").getAsBoolean())return;
        var s=result.getAsJsonObject("observation");
        var fence=Events.fields("world_uuid",c.worldId,"incarnation",c.incarnation,"episode_id",c.episode,
            "tick",c.clock.tick,"snapshot_id",s.get("snapshot_id"),"frame_id",UUID.randomUUID().toString(),
            "camera_id",camera.get("camera_id"),"resource_pack_id",camera.has("resource_pack_id")?camera.get("resource_pack_id").getAsString():"vanilla");
        result.add("frame_fence",fence.deepCopy());fence.add("camera",camera);fence.add("actors",s.get("actors"));
        fence.add("required_chunks",Readiness.chunks());
        for(var player:c.server.getPlayerManager().getPlayerList())
            if(player.getCommandTags().contains("mc_observer")&&ServerPlayNetworking.canSend(player,FencePayload.ID))
                ServerPlayNetworking.send(player,new FencePayload(fence.toString()));
    }
}
