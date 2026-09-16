package mc.camera;

import com.google.gson.JsonObject;
import mc.camera.mixin.RenderChunks;
import net.minecraft.client.MinecraftClient;

public final class ChunkBarrier {
    static JsonObject current;
    static boolean queued;
    public static boolean drawReady;
    public static void begin(MinecraftClient client,JsonObject fence) {
        current=fence;queued=false;drawReady=false;
        if(client.world==null)return;
        client.world.enqueueChunkUpdate(()->{
            if(current!=fence)return;
            queued=true;client.worldRenderer.scheduleTerrainUpdate();
        });
    }
    public static void beforeDraw(MinecraftClient client) {
        drawReady=ClientFence.pending!=null&&ClientFence.applied&&ready(client);
    }
    public static boolean ready(MinecraftClient client) {
        if(!queued||current!=ClientFence.pending||!client.world.hasNoChunkUpdaters())return FrameDiagnostics.waiting(client,"CHUNK_UPDATES");
        if(client.world.getChunkManager().getLightingProvider().hasUpdates())return FrameDiagnostics.waiting(client,"LIGHT_UPDATES");
        if(!client.worldRenderer.isTerrainRenderComplete())return FrameDiagnostics.waiting(client,"MESH_QUEUE");
        for(var chunk:((RenderChunks)client.worldRenderer).visibleChunks())
            if(chunk.needsRebuild()||!((MeshReady)chunk).mcMeshReady())return FrameDiagnostics.waiting(client,"MESH_PENDING "+chunk.getOrigin());
        return true;
    }
}
