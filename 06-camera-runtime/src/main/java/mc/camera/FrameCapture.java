package mc.camera;

import net.minecraft.client.MinecraftClient;
import net.minecraft.client.texture.NativeImage;
import net.minecraft.client.util.ScreenshotRecorder;
import java.nio.file.*;

public final class FrameCapture {
    public static void capture(MinecraftClient client) {
        var fence=ClientFence.pending;if(fence==null||!ClientFence.applied||!ChunkBarrier.drawReady||!ChunkBarrier.ready(client))return;
        String id=java.util.UUID.fromString(fence.get("frame_id").getAsString()).toString();
        var folder=Path.of(System.getProperty("camera.data"),"frames");
        long captureStart=System.nanoTime();
        try(var image=ScreenshotRecorder.takeScreenshot(client.getFramebuffer());var rgb=new NativeImage(256,256,false)) {
            long readback=System.nanoTime();
            int size=Math.min(image.getWidth(),image.getHeight());
            image.resizeSubRectTo((image.getWidth()-size)/2,(image.getHeight()-size)/2,size,size,rgb);
            long resized=System.nanoTime();var pixels=FramePixels.write(rgb,folder,id);
            var ready=fence.deepCopy();ready.remove("actors");ready.remove("required_chunks");
            ReplicaReport.attach(client,ready,fence);
            ready.add("render_state_applied",RenderEnvironment.read(client));
            ready.add("camera_pose",CameraMod.pose);ready.addProperty("interpolation",0);
            ready.addProperty("capture_duration_ns",System.nanoTime()-ClientFence.received);
            ready.addProperty("readback_encode_ns",System.nanoTime()-captureStart);
            ready.addProperty("source_encoding","raw-rgb");ready.add("pixel_timing",pixels);
            ready.addProperty("gpu_readback_ns",readback-captureStart);ready.addProperty("resize_ns",resized-readback);
            ready.addProperty("captured_ns",System.nanoTime());
            ready.addProperty("rendered_dimension",ClientDimension.current(client));
            ready.addProperty("source_width",image.getWidth());ready.addProperty("source_height",image.getHeight());
            Files.writeString(folder.resolve(id+".json.part"),ready.toString());
            Files.move(folder.resolve(id+".json.part"),folder.resolve(id+".json"),StandardCopyOption.REPLACE_EXISTING);
            ClientFence.pending=null;ClientFence.applied=false;
        }catch(Exception error){System.err.println("FRAME_CAPTURE_FAILED "+error);ClientFence.pending=null;}
    }
}
