package mc.camera;

import java.nio.file.*;

public final class FrameFailure {
    public static void write(String reason) {
        var result=ClientFence.pending.deepCopy();result.remove("actors");result.remove("required_chunks");
        result.addProperty("code","OBSERVATION_UNAVAILABLE");result.addProperty("reason",reason);
        var path=Path.of(System.getProperty("camera.data"),"frames",result.get("frame_id").getAsString()+".json");
        try {
            Files.createDirectories(path.getParent());
            var temporary=path.resolveSibling(path.getFileName()+".part");
            Files.writeString(temporary,result.toString());
            Files.move(temporary,path,StandardCopyOption.REPLACE_EXISTING);
        }catch(Exception e){System.err.println("FRAME_FAILURE_WRITE_FAILED "+e);}
        ClientFence.pending=null;ClientFence.applied=false;
    }
}
