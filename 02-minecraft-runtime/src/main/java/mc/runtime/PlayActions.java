package mc.runtime;

import com.google.gson.*;
import mc.contracts.WorldPacket;
import java.util.*;

public final class PlayActions {
    record Input(String session,long until) {}
    static final Map<String,Input> active=new HashMap<>();
    static JsonObject queued;
    static String episode="";
    public static JsonObject submit(Core c,WorldPacket p,JsonObject args) {
        if(!episode.equals(c.episode)){active.clear();queued=null;episode=c.episode;}
        if(!c.clock.mode.equals("PLAY"))throw new IllegalArgumentException("STEP_REQUIRED");
        if(queued!=null)throw new IllegalArgumentException("BUSY");
        int duration=args.get("duration_ticks").getAsInt();
        if(duration<1||duration>10000)throw new IllegalArgumentException("CONFIG_INVALID");
        var frame=args.getAsJsonObject("frame");var frames=new JsonArray();frames.add(frame);
        Actions.validate(c,frames);
        String id=frame.get("actor_uuid").getAsString();
        long first=c.clock.tick+1,last=c.clock.tick+duration;
        c.boundary.committed=true;
        queued=Events.fields("request_id",p.getIdentity().getRequestId(),"frame",frame,
            "applied_tick",first,"input_end_tick",last);
        queued.add("env_session_id",JsonParser.parseString(p.getBodyJson()).getAsJsonObject().get("env_session_id"));
        var result=c.commands.ok();result.addProperty("applied_tick",first);result.addProperty("input_end_tick",last);
        return result;
    }
    public static void clear(){active.clear();queued=null;}
    public static void start(Core c) {
        if(queued==null)return;
        var f=queued.getAsJsonObject("frame");var a=c.actors.all.get(f.get("actor_uuid").getAsString());
        if(a==null||!a.session.equals(f.get("actor_session_id").getAsString()))return;
        var frames=new JsonArray();frames.add(f);
        Actions.apply(c,frames,queued.get("request_id").getAsString());
        active.put(a.id,new Input(a.session,queued.get("input_end_tick").getAsLong()));
    }
    public static void applied(Core c) {
        if(queued==null)return;
        var f=queued.getAsJsonObject("frame");var a=c.actors.all.get(f.get("actor_uuid").getAsString());
        boolean valid=a!=null&&a.session.equals(f.get("actor_session_id").getAsString());
        c.events.emit(valid?"ACTOR_ACTION":"ACTION_CANCELLED",ActionTrace.annotate(c,queued));queued=null;
    }
    public static void expire(Core c) {
        active.entrySet().removeIf(e->{
            var a=c.actors.all.get(e.getKey());var v=e.getValue();
            if(a==null||!c.episode.equals(episode)||!a.session.equals(v.session))return true;
            if(c.clock.tick<v.until)return false;
            Actors.clear(a);return true;
        });
    }
}
