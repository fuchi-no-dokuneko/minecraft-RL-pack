package mc.camera;

import com.google.gson.*;
import java.nio.file.*;
import java.util.concurrent.*;

final class RecordingSink implements AutoCloseable {
    record Frame(byte[] pixels,JsonObject metadata){}
    final ArrayBlockingQueue<Frame> queue=new ArrayBlockingQueue<>(4);
    final Path folder;final Process encoder;final Thread worker;
    volatile boolean closing;int frames,dropped;String error="";
    RecordingSink(Path folder,String binary,int width,int height,int fps) throws Exception {
        this.folder=folder;Files.createDirectories(folder);
        encoder=new ProcessBuilder(binary,"-y","-f","rawvideo","-pixel_format","rgba","-video_size",width+"x"+height,
            "-framerate",String.valueOf(fps),"-i","pipe:0","-an","-c:v","libx264","-threads","2","-preset","ultrafast","-tune","zerolatency",
            "-crf","18","-pix_fmt","yuv420p","-movflags","+faststart",folder.resolve("raw.mp4").toString())
            .redirectError(folder.resolve("encoder.log").toFile()).redirectOutput(ProcessBuilder.Redirect.DISCARD).start();
        worker=new Thread(()->write(width,height,fps),"uat-video-encoder");worker.setDaemon(true);worker.start();
    }
    void offer(byte[] pixels,JsonObject metadata){if(!queue.offer(new Frame(pixels,metadata)))dropped++;}
    void write(int width,int height,int fps) {
        try(var stream=encoder.getOutputStream();var index=Files.newBufferedWriter(folder.resolve("frames.jsonl"))) {
            while(!closing||!queue.isEmpty()) {
                var frame=queue.poll(100,TimeUnit.MILLISECONDS);if(frame==null)continue;
                stream.write(frame.pixels());frame.metadata().addProperty("frame_index",frames++);
                index.write(frame.metadata().toString());index.newLine();
            }
        }catch(Exception failure){error=failure.toString();}
        try {
            if(!encoder.waitFor(20,TimeUnit.SECONDS)){encoder.destroyForcibly();error="ENCODER_TIMEOUT";encoder.waitFor();}
            var result=new JsonObject();result.addProperty("frames",frames);result.addProperty("dropped",dropped);
            result.addProperty("width",width);result.addProperty("height",height);result.addProperty("fps",fps);
            result.addProperty("exit_code",encoder.exitValue());result.addProperty("error",error);
            Files.writeString(folder.resolve("recording.json"),result.toString());
        }catch(Exception failure){System.err.println("RECORDING_CLOSE_FAILED "+failure);}
    }
    public void close(){closing=true;try{worker.join(25000);}catch(InterruptedException e){Thread.currentThread().interrupt();}}
}
