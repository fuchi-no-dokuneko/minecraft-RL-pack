package mc.runtime;

import com.google.gson.Gson;
import java.lang.reflect.*;
import java.util.*;
import net.minecraft.nbt.NbtCompound;
import net.minecraft.util.math.*;

/** Mutable control/navigation counters and vectors; constructor-owned services stay intact. */
final class MotionFields {
    private static final Gson JSON=new Gson();
    static List<Field> fields(Object value) {
        var out=new ArrayList<Field>();
        for(Class<?> t=value.getClass();t!=Object.class;t=t.getSuperclass())for(var f:t.getDeclaredFields()) {
            var kind=f.getType();
            if(!Modifier.isStatic(f.getModifiers())&&!Modifier.isFinal(f.getModifiers())&&
                (kind.isPrimitive()||kind.isEnum()||kind==Vec3d.class||Vec3i.class.isAssignableFrom(kind))) {
                f.setAccessible(true);out.add(f);
            }
        }
        return out;
    }
    static NbtCompound write(Object object) {
        var n=new NbtCompound();
        try {
            for(var f:fields(object)) {
                Object v=f.get(object);
                if(v instanceof Vec3d p)v=new double[]{p.x,p.y,p.z};
                if(v instanceof Vec3i p)v=new int[]{p.getX(),p.getY(),p.getZ()};
                n.putString(f.getDeclaringClass().getName()+":"+f.getName(),JSON.toJson(v));
            }
        }catch(IllegalAccessException e){throw new IllegalStateException("CONTROL_CHECKPOINT_FAILED",e);}
        return n;
    }
    static void read(Object object,NbtCompound n) {
        try {
            for(var f:fields(object)) {
                String key=f.getDeclaringClass().getName()+":"+f.getName();
                if(!n.contains(key))throw new IllegalStateException("CONTROL_SCHEMA_MISMATCH "+key);
                String text=n.getString(key);var kind=f.getType();Object value;
                if(kind==Vec3d.class) {var a=JSON.fromJson(text,double[].class);value=a==null?null:new Vec3d(a[0],a[1],a[2]);}
                else if(Vec3i.class.isAssignableFrom(kind)) {
                    var a=JSON.fromJson(text,int[].class);
                    value=a==null?null:kind==BlockPos.class?new BlockPos(a[0],a[1],a[2]):new Vec3i(a[0],a[1],a[2]);
                } else value=JSON.fromJson(text,kind);
                f.set(object,value);
            }
        }catch(IllegalAccessException e){throw new IllegalStateException("CONTROL_CHECKPOINT_FAILED",e);}
    }
}
