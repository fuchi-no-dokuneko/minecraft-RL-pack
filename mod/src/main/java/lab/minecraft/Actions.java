package lab.minecraft;

import com.google.gson.JsonObject;
import lab.minecraft.rpc.Wire;
import net.minecraft.entity.MovementType;
import net.minecraft.util.math.Vec3d;
import java.util.Map;

public final class Actions {
    public static JsonObject submit(Hub h,Wire.Request r){
        var q=r.getAction();Actor a=h.actor(q.getActorId());Control.validate(h,r,a);
        validateInput(h,a,q);
        if(h.actions.stream().anyMatch(x->x.actorId().equals(a.data.actor_id)&&x.kind().equals(q.getKind())))throw new IllegalArgumentException("ACTION_PENDING");
        a.data.sequence=q.getSequence();
        h.actions.add(new QueuedAction(a.data.actor_id,q.getKind(),()->{
            if(!a.isAlive()||!a.data.lease.equals(q.getLease()))return;
            try{execute(h,a,q);h.event("action",Map.of("request_id",r.getRequestId(),"kind",q.getKind(),"actor_id",a.data.actor_id));}
            catch(IllegalArgumentException e){h.event("action_rejected",Map.of("request_id",r.getRequestId(),"reason",e.getMessage()));}
        }));
        return Json.object(Map.of("queued",true,"sequence",q.getSequence()));
    }
    public static void validateInput(Hub h,Actor a,Wire.ActorAction q){
        if(!java.util.Set.of("move","jump","aim","attack","shoot","ability","craft","equip","unequip","drop","dig","place","pickup","inventory_move").contains(q.getKind()))throw new IllegalArgumentException("UNSUPPORTED_ACTION");
        if(!Double.isFinite(q.getYaw()))throw new IllegalArgumentException("INVALID_AIM");
        if(!Double.isFinite(q.getDx())||!Double.isFinite(q.getDz())||Math.abs(q.getDx())>1||Math.abs(q.getDz())>1)throw new IllegalArgumentException("INVALID_MOVEMENT");
        if(q.getKind().equals("attack")||q.getKind().equals("shoot"))Combat.validate(h,a,q);
        if(q.getKind().equals("ability"))Abilities.validate(h,a,q);
        InventoryCheck.validate(h,a,q);
    }
    static void execute(Hub h,Actor a,Wire.ActorAction q){
        switch(q.getKind()){
            case "move" -> a.move(MovementType.SELF,new Vec3d(q.getDx()*.25,0,q.getDz()*.25));
            case "jump" -> {if(a.isOnGround())a.setVelocity(a.getVelocity().x,.42,a.getVelocity().z);}
            case "aim" -> {a.setYaw((float)net.minecraft.util.math.MathHelper.wrapDegrees(q.getYaw()));a.setHeadYaw(a.getYaw());}
            case "attack","shoot" -> Combat.hit(h,a,q);
            case "ability" -> Abilities.use(h,a,q);
            case "craft","equip","unequip","drop","dig","place","pickup","inventory_move" -> InventoryActions.use(h,a,q);
            default -> throw new IllegalArgumentException("UNSUPPORTED_ACTION");
        }
    }
}
