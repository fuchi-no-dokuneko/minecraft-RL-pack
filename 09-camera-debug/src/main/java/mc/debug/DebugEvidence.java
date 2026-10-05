package mc.debug;

import com.google.gson.*;
import java.util.*;

final class DebugEvidence {
    static long last;
    static void write(List<String> rows,int page,int pages) {
        long now=System.nanoTime();if(now-last<50000000)return;last=now;
        var out=new JsonObject();out.addProperty("module","mc_camera_debug");
        out.addProperty("enabled",DebugState.enabled);out.addProperty("status",DebugState.status);
        out.addProperty("drawn_ns",now);out.addProperty("page",page);out.addProperty("pages",pages);
        if(DebugState.world!=null)for(String key:new String[]{"world_uuid","incarnation","episode_id","tick","snapshot_id"})
            out.add(key,DebugState.world.get(key));
        if(DebugState.actor!=null)out.add("actor_uuid",DebugState.actor.get("actor_uuid"));
        if(DebugState.view!=null)out.add("view_seq",DebugState.view.get("view_seq"));
        out.add("lines",new Gson().toJsonTree(rows));JsonFiles.write("debug-rendered.json",out);
    }
}
