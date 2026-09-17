package mc.camera;

import com.google.gson.*;
import mc.visual.ViewPayload;
import net.fabricmc.fabric.api.client.networking.v1.ClientPlayNetworking;
import net.fabricmc.fabric.api.networking.v1.PayloadTypeRegistry;
import net.minecraft.client.MinecraftClient;
import java.nio.file.*;

public final class LiveView {
    static JsonObject latest,applied,shown;
    static long written=-1;
    public static void install() {
        if(!net.fabricmc.loader.api.FabricLoader.getInstance().isModLoaded("mc_runtime"))
            PayloadTypeRegistry.playS2C().register(ViewPayload.ID,ViewPayload.CODEC);
        ClientPlayNetworking.registerGlobalReceiver(ViewPayload.ID,(payload,context)->{
            var view=JsonParser.parseString(payload.json()).getAsJsonObject();
            if(view.get("camera_id").getAsString().equals(System.getProperty("camera.id","uat")))latest=view;
        });
    }
    public static void clear(){latest=null;applied=null;shown=null;written=-1;HumanAppearance.clear();}
    public static void apply(MinecraftClient c) {
        applied=null;
        if(ClientFence.pending!=null||latest==null||c.world==null||c.currentScreen!=null||c.getOverlay()!=null)return;
        if(!latest.get("code").getAsString().equals("OK"))return;
        if(!ResourcePacks.ready(c,latest.getAsJsonObject("camera").get("resource_pack_id").getAsString()))return;
        for(var item:latest.getAsJsonArray("required_chunks")) {
            var p=item.getAsJsonArray();if(!c.world.getChunkManager().isChunkLoaded(p.get(0).getAsInt(),p.get(1).getAsInt()))return;
        }
        if(!EntityReplica.apply(c,latest))return;
        CameraMod.pose=CameraPose.from(latest);ClientFence.hiddenEntity=FirstPersonTarget.hidden(latest);applied=latest;
    }
    public static void record(MinecraftClient c) {
        if(applied==null||ClientFence.pending!=null||!c.worldRenderer.isTerrainRenderComplete()||written==applied.get("view_seq").getAsLong())return;
        shown=applied;
        var state=applied.deepCopy();state.remove("required_chunks");
        state.add("human_appearance",HumanAppearance.read(c,applied));
        state.add("vehicles_applied",VehicleReplica.read(c,applied));
        var camera=c.gameRenderer.getCamera();var p=camera.getPos();
        state.add("rendered_pose",mc.visual.CameraGeometry.pose(p.x,p.y,p.z,camera.getYaw(),camera.getPitch(),CameraMod.pose.get("fov").getAsDouble()));
        state.addProperty("rendered_ns",System.nanoTime());
        state.addProperty("resource_ready_ns",ResourcePacks.readyNs);
        var file=Path.of(System.getProperty("camera.data"),"view.json");
        try {
            Files.writeString(file.resolveSibling("view.json.part"),state.toString());
            Files.move(file.resolveSibling("view.json.part"),file,StandardCopyOption.REPLACE_EXISTING);
            written=applied.get("view_seq").getAsLong();
        }catch(Exception e){System.err.println("CAMERA_VIEW_WRITE_FAILED "+e);}
    }
}
