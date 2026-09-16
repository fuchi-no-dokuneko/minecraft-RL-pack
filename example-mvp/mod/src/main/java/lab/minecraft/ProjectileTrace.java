package lab.minecraft;

import java.util.*;

public final class ProjectileTrace {
    public static List<Map<String,Object>> get(Hub h){
        List<Map<String,Object>> result=new ArrayList<>();
        for(var e:h.world().iterateEntities())if(e instanceof Bullet b){
            result.add(Map.of("position",List.of(b.getX(),b.getY(),b.getZ()),
                "velocity",List.of(b.getVelocity().x,b.getVelocity().y,b.getVelocity().z),
                "age",b.age,"owner",b.getOwner() instanceof Actor a?a.data.actor_id:""));
        }
        result.sort(Comparator.comparing(Object::toString));return result;
    }
}
