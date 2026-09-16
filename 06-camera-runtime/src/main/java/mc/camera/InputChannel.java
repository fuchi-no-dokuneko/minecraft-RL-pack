package mc.camera;

import com.google.gson.*;
import java.nio.file.*;

public final class InputChannel {
    public static JsonObject state=new JsonObject();
    static final Path folder=Path.of(System.getProperty("camera.data"));
    public static void refresh() {
        try {state=JsonParser.parseString(Files.readString(folder.resolve("input-state.json"))).getAsJsonObject();}
        catch(Exception ignored){}
    }
    public static boolean active(){return state.has("lease")&&!state.get("lease").isJsonNull();}
    public static JsonObject actor() {
        if(!active())return null;
        String id=state.getAsJsonObject("lease").get("actor_uuid").getAsString();
        for(var e:state.getAsJsonArray("actors"))if(e.getAsJsonObject().get("actor_uuid").getAsString().equals(id))return e.getAsJsonObject();
        return null;
    }
    public static void send(String operation,JsonObject value) {
        if(!state.has("episode_id")||state.get("episode_id").isJsonNull())return;
        value.addProperty("operation",operation);value.addProperty("sent_ms",System.currentTimeMillis());
        value.add("episode_id",state.get("episode_id"));
        try {
            var dir=folder.resolve("input");Files.createDirectories(dir);
            var path=dir.resolve(String.format("%020d.json",System.nanoTime()));
            Files.writeString(path.resolveSibling(path.getFileName()+".part"),value.toString());
            Files.move(path.resolveSibling(path.getFileName()+".part"),path,StandardCopyOption.REPLACE_EXISTING);
        }catch(Exception e){System.err.println("NATIVE_INPUT_WRITE_FAILED "+e);}
    }
}
