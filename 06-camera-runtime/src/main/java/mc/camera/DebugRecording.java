package mc.camera;

import com.google.gson.*;
import java.nio.file.*;
import java.util.Objects;

final class DebugRecording {
    static void attach(JsonObject frame,Path data) {
        try {
            var file=data.resolve("debug-rendered.json");
            if(System.currentTimeMillis()-Files.getLastModifiedTime(file).toMillis()>500)return;
            var debug=JsonParser.parseString(Files.readString(file)).getAsJsonObject();
            for(String key:new String[]{"world_uuid","incarnation","episode_id","tick","view_seq"})
                if(!Objects.equals(frame.get(key),debug.get(key)))return;
            frame.add("debug",debug);
        }catch(Exception ignored){}
    }
}
