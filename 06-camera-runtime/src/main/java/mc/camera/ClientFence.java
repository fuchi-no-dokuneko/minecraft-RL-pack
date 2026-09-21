package mc.camera;

import com.google.gson.*;
import mc.visual.FencePayload;
import net.fabricmc.fabric.api.client.networking.v1.ClientPlayNetworking;
import net.fabricmc.fabric.api.networking.v1.PayloadTypeRegistry;
import net.minecraft.client.MinecraftClient;
import net.minecraft.entity.LivingEntity;

public final class ClientFence {
    public static JsonObject pending;
    public static boolean applied;
    public static long received;
    public static String hiddenEntity="";
    public static void install() {
        if(!net.fabricmc.loader.api.FabricLoader.getInstance().isModLoaded("mc_runtime"))
            PayloadTypeRegistry.playS2C().register(FencePayload.ID,FencePayload.CODEC);
        ClientPlayNetworking.registerGlobalReceiver(FencePayload.ID,(payload,context)->{
            var f=JsonParser.parseString(payload.json()).getAsJsonObject();
            if(!f.get("camera_id").getAsString().equals(System.getProperty("camera.id","uat")))return;
            hiddenEntity=FirstPersonTarget.hidden(f);
            pending=f;applied=false;received=System.nanoTime();CameraMod.pose=CameraPose.from(f);
            ChunkBarrier.begin(context.client(),f);
        });
    }
    public static boolean apply(MinecraftClient c) {
        applied=false;
        if(pending==null||c.world==null||c.currentScreen!=null||c.getOverlay()!=null)return false;
        if(!ClientDimension.matches(c,pending))return false;
        ViewEpoch.apply(c,pending);
        if(!ResourcePacks.ready(c,pending.get("resource_pack_id").getAsString())) {
            if(!ResourcePacks.failure.isEmpty())FrameFailure.write(ResourcePacks.failure);
            return false;
        }
        for(var item:pending.getAsJsonArray("required_chunks")) {
            var p=item.getAsJsonArray();if(!c.world.getChunkManager().isChunkLoaded(p.get(0).getAsInt(),p.get(1).getAsInt()))return false;
        }
        if(!EntityReplica.apply(c,pending))return false;
        pending.addProperty("resource_ready_ns",ResourcePacks.readyNs);
        applied=true;return true;
    }
}
