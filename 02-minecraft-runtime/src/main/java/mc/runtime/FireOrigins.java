package mc.runtime;

import com.google.gson.JsonObject;
import net.minecraft.entity.*;
import net.minecraft.item.ItemStack;

public final class FireOrigins {
    public static JsonObject read(Entity target) {
        var value=((FireEvidence)target).mc$fireOrigin();
        return value==null?null:value.deepCopy();
    }
    public static void set(Entity target,JsonObject origin) {
        ((FireEvidence)target).mc$fireOrigin(origin==null?null:origin.deepCopy());
    }
    public static void ignite(Entity target,float seconds,JsonObject origin) {
        int before=target.getFireTicks();target.setOnFireFor(seconds);
        if(target.getFireTicks()>before)set(target,origin);
    }
    public static JsonObject damage(Core c,LivingEntity victim,String kind) {
        if(kind.equals("inFire")||kind.equals("lava")) {
            var origin=DamageSourceData.actor(c,null,ItemStack.EMPTY);
            origin.addProperty("ignition_kind",kind);set(victim,origin);
        }
        return kind.equals("onFire")?read(victim):null;
    }
}
