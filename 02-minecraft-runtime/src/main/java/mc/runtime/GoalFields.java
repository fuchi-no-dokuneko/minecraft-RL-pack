package mc.runtime;

import com.google.gson.Gson;
import java.lang.reflect.*;
import java.util.*;
import net.minecraft.entity.*;
import net.minecraft.entity.ai.goal.Goal;
import net.minecraft.nbt.NbtCompound;

/** Version-bound mutable goal scalars and entity references; no object graph loading. */
final class GoalFields {
    private static final Gson JSON=new Gson();
    static List<Field> fields(Goal goal) {
        var out=new ArrayList<Field>();
        for(Class<?> type=goal.getClass();type!=Goal.class;type=type.getSuperclass())
            for(var f:type.getDeclaredFields())
                if(!Modifier.isStatic(f.getModifiers())&&!Modifier.isFinal(f.getModifiers())&&
                    (f.getType().isPrimitive()||Entity.class.isAssignableFrom(f.getType()))) {
                    f.setAccessible(true);out.add(f);
                }
        return out;
    }
    static NbtCompound write(Goal goal) {
        var n=new NbtCompound();
        try {
            for(var f:fields(goal)) {
                Object value=f.get(goal);String key=f.getDeclaringClass().getName()+":"+f.getName();
                n.putString(key,f.getType().isPrimitive()?JSON.toJson(value):value==null?"":((Entity)value).getUuidAsString());
            }
        }catch(IllegalAccessException e){throw new IllegalStateException("GOAL_CHECKPOINT_FAILED",e);}
        return n;
    }
    static Entity entity(Core c,String uuid) {
        if(uuid.isEmpty())return null;
        for(var actor:c.actors.all.values())if(actor.entity.getUuidAsString().equals(uuid))return actor.entity;
        for(var world:c.server.getWorlds()) {var e=world.getEntity(UUID.fromString(uuid));if(e!=null)return e;}
        throw new IllegalStateException("GOAL_TARGET_UNAVAILABLE "+uuid);
    }
    static void read(Core c,Goal goal,NbtCompound n) {
        try {
            for(var f:fields(goal)) {
                String key=f.getDeclaringClass().getName()+":"+f.getName();
                if(!n.contains(key))throw new IllegalStateException("GOAL_SCHEMA_MISMATCH "+key);
                f.set(goal,f.getType().isPrimitive()?JSON.fromJson(n.getString(key),f.getType()):entity(c,n.getString(key)));
            }
        }catch(IllegalAccessException e){throw new IllegalStateException("GOAL_CHECKPOINT_FAILED",e);}
    }
}
