package lab.minecraft;

import com.google.gson.JsonObject;
import java.util.*;
import lab.minecraft.rpc.Wire;

public final class Control {
    public static JsonObject acquire(Hub h,Wire.Request r){
        Actor a=h.actor(r.getActorId());String owner=r.getController();
        if(!Set.of("HUMAN","RL","MCP","BUILTIN").contains(owner))throw new IllegalArgumentException("INVALID_CONTROLLER");
        if(!a.data.lease.isEmpty())throw new IllegalArgumentException("CONTROL_OCCUPIED:"+a.data.controller);
        RpcConnections.check(r);
        a.data.controller=owner;a.data.lease=UUID.randomUUID().toString();a.data.sequence=0;RpcConnections.bind(a,r);
        h.event("control_acquired",Map.of("actor_id",a.data.actor_id,"controller",owner,"request_id",r.getRequestId()));
        return Json.object(Map.of("lease",a.data.lease,"controller",owner));
    }
    public static JsonObject release(Hub h,Wire.Request r){
        Actor a=h.actor(r.getActorId());
        if(!a.data.lease.equals(Json.str(Json.parse(r.getDataJson()),"lease",""))||a.data.lease.isEmpty())throw new IllegalArgumentException("INVALID_LEASE");
        h.actions.removeIf(q->q.actorId().equals(a.data.actor_id));RpcConnections.unbind(a);
        a.data.lease="";a.data.controller="BUILTIN";
        h.event("control_released",Map.of("actor_id",a.data.actor_id,"request_id",r.getRequestId()));
        return ActorSnapshot.get(a);
    }
    public static void validate(Hub h,Wire.Request r,Actor a){
        var action=r.getAction();
        if(!h.episode.equals(r.getEpisodeId()))throw new IllegalArgumentException("WRONG_EPISODE");
        if(a.data.lease.isEmpty()||!a.data.lease.equals(action.getLease()))throw new IllegalArgumentException("INVALID_LEASE");
        if(action.getSequence()<=a.data.sequence)throw new IllegalArgumentException("STALE_SEQUENCE");
    }
}
