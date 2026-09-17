package mc.runtime;

import com.google.gson.JsonObject;
import net.minecraft.entity.LivingEntity;
import net.minecraft.entity.damage.DamageSource;

public record DamageSample(float health,float absorption,JsonObject data) {
    public static DamageSample begin(LivingEntity victim,DamageSource source) {
        var c=RuntimeMod.active;JsonObject data=null;
        if(c!=null&&c.ready&&c.actors.find(victim)!=null) {
            data=DamageSourceData.read(c,source,victim);var p=victim.getPos();
            data.add("position",Events.fields("p",new double[]{p.x,p.y,p.z}).get("p"));
            data.addProperty("dimension_id",victim.getWorld().getRegistryKey().getValue().toString());
        }
        return new DamageSample(victim.getHealth(),victim.getAbsorptionAmount(),data);
    }
}
