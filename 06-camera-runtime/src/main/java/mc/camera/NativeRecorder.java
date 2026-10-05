package mc.camera;

import com.google.gson.*;
import net.minecraft.client.MinecraftClient;
import net.minecraft.client.util.ScreenshotRecorder;
import java.nio.*;
import java.nio.file.*;

public final class NativeRecorder {
    static final Path data=Path.of(System.getProperty("camera.data"));
    static RecordingSink sink;static JsonObject config;static long checked,modified=-1,next;
    public static void capture(MinecraftClient c) {
        if(!System.getProperty("camera.id","uat").equals("uat"))return;
        long now=System.nanoTime();
        try {
            if(now-checked>250000000) {
                checked=now;var path=data.resolve("recording-control.json");
                long stamp=Files.exists(path)?Files.getLastModifiedTime(path).toMillis():-1;
                if(stamp!=modified) {
                    if(sink!=null){sink.close();sink=null;}
                    config=stamp<0?null:JsonParser.parseString(Files.readString(path)).getAsJsonObject();modified=stamp;
                    if(config!=null&&!config.get("enabled").getAsBoolean())config=null;
                }
            }
            if(config==null||c.world==null||now<next||LiveView.shown==null||LiveView.shown!=LiveView.latest)return;
            int fps=config.has("fps")?config.get("fps").getAsInt():15;
            if(fps<1||fps>30)throw new IllegalArgumentException("Invalid recording FPS");
            next=now+1000000000/fps;
            try(var image=ScreenshotRecorder.takeScreenshot(c.getFramebuffer())) {
                if(sink==null) {
                    String id=config.get("id").getAsString();if(!id.matches("[a-z0-9_-]{1,48}"))throw new IllegalArgumentException("Invalid recording ID");
                    sink=new RecordingSink(data.resolve("recordings").resolve(id),config.get("encoder").getAsString(),image.getWidth(),image.getHeight(),fps);
                    image.writeTo(sink.folder.resolve("first.png"));
                }
                var bytes=ByteBuffer.allocate(image.getWidth()*image.getHeight()*4).order(ByteOrder.LITTLE_ENDIAN);
                bytes.asIntBuffer().put(image.copyPixelsRgba());
                var meta=LiveView.shown.deepCopy();meta.remove("required_chunks");meta.addProperty("captured_ns",now);
                DebugRecording.attach(meta,data);
                sink.offer(bytes.array(),meta);
            }
        }catch(Exception failure){System.err.println("RECORDING_FAILED "+failure);if(sink!=null)sink.close();sink=null;config=null;}
    }
    public static void close(){if(sink!=null){sink.close();sink=null;}}
}
