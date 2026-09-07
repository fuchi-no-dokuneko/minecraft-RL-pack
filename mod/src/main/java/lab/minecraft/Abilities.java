package lab.minecraft;

import lab.minecraft.rpc.Wire;

public final class Abilities {
    public static void validate(Hub h,Actor a,Wire.ActorAction q){
        if(!a.data.abilities.contains(q.getAbility()))throw new IllegalArgumentException("UNKNOWN_ABILITY");
        if(h.tick()<a.data.ability_ready)throw new IllegalArgumentException("ABILITY_COOLDOWN");
        switch(q.getAbility()){
            case "summon" -> Spawns.checkSummon(h,a);
            case "breed" -> Breeding.validate(h,a,h.actor(q.getTargetId()));
            case "resurrect" -> Revival.validate(h,a,q.getTargetId());
            case "region" -> RegionEffects.validate(a);
        }
    }
    public static void use(Hub h,Actor a,Wire.ActorAction q){
        validate(h,a,q);
        switch(q.getAbility()){
            case "summon" -> Spawns.summon(h,a);
            case "resurrect" -> Revival.revive(h,a,q.getTargetId());
            case "region" -> RegionEffects.use(h,a);
            case "breed" -> Breeding.pair(h,a,h.actor(q.getTargetId()));
            default -> throw new IllegalArgumentException("UNKNOWN_ABILITY");
        }
        int cooldown=switch(q.getAbility()){
            case "summon" -> Math.max(1,(int)Math.ceil(Content.value("summon","cooldown_ticks")/
                SpawnPolicy.rate(SpawnRegions.at(a.getX(),a.getY(),a.getZ()),"skill")));
            case "resurrect" -> Content.value("revival","cooldown_ticks");default -> 20;
        };
        a.data.ability_ready=h.tick()+cooldown;
    }
}
