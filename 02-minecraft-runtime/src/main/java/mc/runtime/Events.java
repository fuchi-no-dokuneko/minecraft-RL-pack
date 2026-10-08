package mc.runtime;

import com.google.gson.*;
import java.nio.file.*;
import java.util.*;

public final class Events {
    final Core core;
    long sequence;
    final Deque<JsonObject> entries=new ArrayDeque<>();
    public Events(Core core){this.core=core;}
    public void reset(){sequence=0;entries.clear();}
    public JsonObject emit(String type,JsonObject payload) {
        core.boundary.committed=true;
        var e=new JsonObject();e.addProperty("world_uuid",core.worldId);
        e.addProperty("incarnation",core.incarnation);e.addProperty("episode_id",core.episode);
        e.addProperty("tick",core.clock.tick);e.addProperty("event_seq",++sequence);
        e.addProperty("event_id",core.episode+":"+sequence);e.addProperty("event_type",type);
        e.add("payload",payload);entries.addLast(e);
        while(entries.size()>10000)entries.removeFirst();
        core.driver.send("event",type,e,"");
        try {Files.writeString(Path.of("domain-events.jsonl"),e+"\n",StandardOpenOption.CREATE,StandardOpenOption.APPEND);}
        catch(java.io.IOException error){throw new IllegalStateException("EVENT_WRITE_FAILED",error);}
        return e;
    }
    public JsonArray after(long cursor) {
        if(!entries.isEmpty()&&cursor<entries.getFirst().get("event_seq").getAsLong()-1)
            throw new IllegalArgumentException("CURSOR_EXPIRED");
        var out=new JsonArray();
        for(var e:entries)if(e.get("event_seq").getAsLong()>cursor&&out.size()<100)out.add(e.deepCopy());
        return out;
    }
    public static JsonObject fields(Object... pairs) {
        var j=new JsonObject();var gson=new Gson();
        for(int i=0;i<pairs.length;i+=2)j.add(pairs[i].toString(),gson.toJsonTree(pairs[i+1]));
        return j;
    }
}
