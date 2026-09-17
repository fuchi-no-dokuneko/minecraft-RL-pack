package mc.probe;

import mc.runtime.*;
import com.google.gson.*;
import java.nio.charset.StandardCharsets;
import java.util.UUID;

public final class SystemInputs {
    public static void apply(Core c,int tick) {
        var frames=new JsonArray();
        var h=c.actors.all.values().stream().filter(a->a.species.equals("human_r")).findFirst().orElseThrow();
        var w=c.actors.all.values().stream().filter(a->a.species.equals("witch_r")).findFirst().orElseThrow();
        if(tick==1)frames.add(operation(h,"storage",Events.fields("operation","withdraw","human_r_uuid",h.id,"item",Events.fields("item_id","mc:tnt_cannon","count",1))));
        if(tick==2)frames.add(operation(h,"reproduce",Events.fields("block_pos",new int[]{-5,64,-10})));
        if(tick==20) {
            var f=operation(h,"fire_tnt",new JsonObject());f.add("look",Events.fields("yaw",0,"pitch",-90));frames.add(f);
        }
        if(tick==10||tick==400||tick==500)frames.add(operation(w,"cast_potion",Events.fields(
            "potion_kind",tick==10?"SUMMON":tick==400?"COMMAND":"REVIVE",
            "launch_direction",Events.fields("x",0,"y",0,"z",tick==10?1:-1))));
        if(tick==150||tick==250) {
            var f=frame(w);f.add("move",Events.fields("world_dx",tick==150?1:0,"world_dz",0));frames.add(f);
        }
        if(frames.isEmpty())return;
        try {
            Actions.validate(c,frames);Actions.apply(c,frames,UUID.nameUUIDFromBytes(("system:"+tick).getBytes(StandardCharsets.UTF_8)).toString());
        } catch(IllegalArgumentException e) {
            c.events.emit("PROBE_ACTION_REJECTED",Events.fields("input_tick",tick,"code",e.getMessage()));
        }
    }
    static JsonObject frame(ActorState a){return Events.fields("actor_uuid",a.id,"actor_session_id",a.session);}
    static JsonObject operation(ActorState a,String name,JsonObject args) {
        var f=frame(a);f.add("operation",Events.fields("action_type",name,"args",args));return f;
    }
}
