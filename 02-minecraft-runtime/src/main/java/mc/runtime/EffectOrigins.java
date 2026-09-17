package mc.runtime;

import com.google.gson.JsonObject;
import net.minecraft.entity.*;
import net.minecraft.entity.effect.*;
import net.minecraft.item.ItemStack;
import net.minecraft.registry.Registries;

public final class EffectOrigins {
    record Active(LivingEntity victim,StatusEffectInstance effect) {}
    private static final ThreadLocal<Active> ACTIVE=new ThreadLocal<>();
    public static JsonObject source(Entity source) {
        var c=RuntimeMod.active;if(c==null||!c.ready)return null;
        if(source instanceof LaunchEvidence e&&e.mc$launch()!=null)return e.mc$launch().deepCopy();
        var owner=source instanceof Ownable o?o.getOwner():source;
        var data=DamageSourceData.actor(c,owner,source instanceof LivingEntity l?l.getMainHandStack():ItemStack.EMPTY);
        if(source instanceof Ownable)data.addProperty("weapon_snapshot_coverage","PENDING");
        data.addProperty("source_entity_uuid",source==null?null:source.getUuidAsString());
        return data;
    }
    public static void attach(StatusEffectInstance effect,Entity source) {
        var e=(EffectEvidence)effect;if(e.mc$origin()==null)e.mc$origin(source(source));
    }
    public static boolean apply(LivingEntity target,StatusEffectInstance effect,Entity cause,Entity carrier) {
        // Native custom arrow effects can be reused: each target needs its own evidence.
        var copy=copy(effect);
        ((EffectEvidence)copy).mc$origin(source(carrier));
        return target.addStatusEffect(copy,cause);
    }
    private static StatusEffectInstance copy(StatusEffectInstance e) {
        var hidden=((EffectEvidence)e).mc$hidden();
        var out=new StatusEffectInstance(e.getEffectType(),e.getDuration(),e.getAmplifier(),e.isAmbient(),
            e.shouldShowParticles(),e.shouldShowIcon(),hidden==null?null:copy(hidden));
        ((EffectEvidence)out).mc$origin(((EffectEvidence)e).mc$origin());return out;
    }
    public static boolean tick(StatusEffect type,StatusEffectInstance effect,LivingEntity victim,int amplifier) {
        var previous=ACTIVE.get();ACTIVE.set(new Active(victim,effect));
        try{return type.applyUpdateEffect(victim,amplifier);}
        finally{if(previous==null)ACTIVE.remove();else ACTIVE.set(previous);}
    }
    public static JsonObject current(LivingEntity victim) {
        var a=ACTIVE.get();if(a==null||a.victim()!=victim)return null;
        var origin=((EffectEvidence)a.effect()).mc$origin();if(origin==null)return null;
        var out=origin.deepCopy();
        out.addProperty("effect_id",Registries.STATUS_EFFECT.getId(a.effect().getEffectType().value()).toString());
        out.addProperty("effect_amplifier",a.effect().getAmplifier());return out;
    }
}
