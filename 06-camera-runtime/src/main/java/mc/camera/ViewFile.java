package mc.camera;

import com.google.gson.JsonObject;
import java.nio.file.*;

public final class ViewFile {
    public static boolean write(JsonObject state) {
        var file=Path.of(System.getProperty("camera.data"),"view.json");
        try {
            var part=file.resolveSibling("view.json.part");
            Files.writeString(part,state.toString());
            Files.move(part,file,StandardCopyOption.REPLACE_EXISTING);return true;
        }catch(Exception e){System.err.println("CAMERA_VIEW_WRITE_FAILED "+e);return false;}
    }
}
