package lab.minecraft;

import lab.minecraft.rpc.Wire;
import java.util.*;

public final class Builtin {
    public static void tick(Hub h){
        for(var a:h.actors()){
            if(!a.data.controller.equals("BUILTIN"))continue;
            var target=h.actors().stream().filter(t->!t.data.faction.equals(a.data.faction))
                .min(Comparator.comparingDouble(a::squaredDistanceTo)).orElse(null);
            if(target==null||a.distanceTo(target)>16)continue;
            var q=Wire.ActorAction.newBuilder().setActorId(a.data.actor_id).setTargetId(target.data.actor_id);
            if(a.distanceTo(target)<=3)q.setKind("attack");
            else{
                var v=target.getPos().subtract(a.getPos()).normalize();q.setKind("move").setDx(v.x).setDz(v.z);
            }
            if(h.tick()%100==0&&a.data.abilities.contains("summon"))q.setKind("ability").setAbility("summon");
            try{
                var action=q.build();Actions.validateInput(h,a,action);Actions.execute(h,a,action);
                h.event("action",Map.of("request_id","builtin-"+h.tick()+"-"+a.data.actor_id,
                    "actor_id",a.data.actor_id,"source","BUILTIN","kind",action.getKind()));
            }catch(IllegalArgumentException ignored){}
        }
    }
}
