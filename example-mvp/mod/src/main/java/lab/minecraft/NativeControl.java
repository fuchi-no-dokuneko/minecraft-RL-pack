package lab.minecraft;

import java.util.*;
import lab.minecraft.rpc.Wire;
import net.minecraft.server.network.ServerPlayerEntity;

public final class NativeControl {
    private record Session(String actorId,String lease){}
    private static final Map<UUID,Session> sessions=new HashMap<>();
    public static void reset(){sessions.clear();}
    public static void disconnect(Hub h,ServerPlayerEntity p){
        if(!sessions.containsKey(p.getUuid()))return;release(h,p);h.ticks.requestFreeze();
        h.event("control_disconnected",Map.of("login_uuid",p.getUuidAsString(),"policy","FROZEN"));
    }
    public static void release(Hub h,ServerPlayerEntity p){
        var s=sessions.remove(p.getUuid());if(s==null)return;
        try{Control.release(h,Wire.Request.newBuilder().setRequestId(UUID.randomUUID().toString())
            .setActorId(s.actorId()).setDataJson(Json.GSON.toJson(Map.of("lease",s.lease()))).build());}
        catch(IllegalArgumentException ignored){}
    }
    public static void handle(Hub h,ServerPlayerEntity p,String json){
        if(h==null)return;String id="invalid";
        try{
            var q=Json.parse(json);id=Json.str(q,"request_id","");String kind=Json.str(q,"kind","");
            if(id.isBlank())throw new IllegalArgumentException("MISSING_REQUEST_ID");
            if(kind.equals("take")){
                release(h,p);String actor=Json.str(q,"actor_id","human");
                var r=Control.acquire(h,Wire.Request.newBuilder().setActorId(actor).setController("HUMAN").setRequestId(id).build());
                sessions.put(p.getUuid(),new Session(actor,r.get("lease").getAsString()));
            }else if(kind.equals("release"))release(h,p);
            else{
                var s=sessions.get(p.getUuid());if(s==null)throw new IllegalArgumentException("NO_CONTROL");
                var a=h.actor(s.actorId());var action=ActionPacket.read(q).setActorId(s.actorId()).setLease(s.lease()).setSequence(a.data.sequence+1);
                if(action.getTargetId().isEmpty()&&(kind.equals("attack")||kind.equals("shoot")))
                    h.actors().stream().filter(t->!t.data.faction.equals(a.data.faction))
                        .min(Comparator.comparingDouble(a::squaredDistanceTo)).ifPresent(t->action.setTargetId(t.data.actor_id));
                Actions.submit(h,Wire.Request.newBuilder().setRequestId(id).setExpectedTick(h.tick())
                    .setEpisodeId(Json.str(q,"episode_id","")).setAction(action).build());
            }
            h.event("native_input",Map.of("request_id",id,"kind",kind,"login_uuid",p.getUuidAsString()));
        }catch(Exception e){h.event("native_rejected",Map.of("request_id",id,"reason",e.toString()));}
    }
}
