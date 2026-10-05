package mc.debug;

import com.google.gson.*;
import java.util.*;

final class DebugState {
    static boolean enabled=true;
    static int page,actorIndex;
    static JsonObject config,feed,world,actor,view;
    static String status="WAITING FOR DEBUG DATA",requested="";
    static void refresh() {
        var next=JsonFiles.read("debug-config.json");
        if(next!=null&&next!=config) {
            config=next;
            if(next.has("enabled"))enabled=next.get("enabled").getAsBoolean();
            if(next.has("page"))page=Math.max(0,next.get("page").getAsInt());
            if(next.has("actor_index"))actorIndex=Math.max(0,next.get("actor_index").getAsInt());
            requested=next.has("actor_uuid")?next.get("actor_uuid").getAsString():"";
        }
        feed=JsonFiles.read("debug-state.json");view=JsonFiles.read("view.json");world=null;actor=null;
        status="WAITING FOR MATCHING VIEW";
        if(feed==null||view==null||!JsonFiles.fresh("debug-state.json"))return;
        if(!Fields.text(feed,"code").equals("OK")||!Fields.text(view,"available").equals("true"))return;
        var candidate=feed.getAsJsonObject("observation");if(candidate==null)return;
        for(String key:new String[]{"world_uuid","incarnation","episode_id","tick"})
            if(!Objects.equals(candidate.get(key),view.get(key)))return;
        if(!Objects.equals(feed.get("view_seq"),view.get("view_seq")))return;
        world=candidate;status="SNAPSHOT READY";
        var actors=world.getAsJsonArray("actors");if(actors==null||actors.isEmpty())return;
        String target=requested;
        if(target.isEmpty())target=Fields.text(view,"camera.actor_uuid");
        actor=actors.get(Math.floorMod(actorIndex,actors.size())).getAsJsonObject();
        for(var item:actors)if(Fields.text(item,"actor_uuid").equals(target)){actor=item.getAsJsonObject();break;}
    }
    static void nextActor(){actorIndex++;page=0;requested="*";}
}
