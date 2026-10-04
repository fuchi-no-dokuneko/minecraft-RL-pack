package mc.runtime;

import com.google.gson.JsonObject;

public final class PlayerVitals {
    public static JsonObject read(HumanPlayer p) {
        var out=Events.fields("air",p.getAir(),"max_air",p.getMaxAir(),"fall_distance",p.fallDistance,
            "on_ground",p.isOnGround(),"submerged",p.isSubmergedInWater(),
            "swimming",p.isSwimming(),"gliding",p.isFallFlying(),
            "horizontal_collision",p.horizontalCollision,"vertical_collision",p.verticalCollision);
        var abilities=p.getAbilities();
        out.addProperty("using_item",p.isUsingItem());out.addProperty("active_hand",p.getActiveHand().name());
        out.addProperty("blocking",p.isBlocking());
        out.addProperty("teleport_pending",p.isInTeleportationState());
        out.addProperty("portal_cooldown",p.getPortalCooldown());
        out.add("sleep",PlayerSleep.read(p));
        out.addProperty("can_glide",PlayerFlight.ready(p));
        out.add("experience",Events.fields("level",p.experienceLevel,"progress",p.experienceProgress,
            "total",p.totalExperience,"enchanting_seed",p.getEnchantmentTableSeed()));
        out.add("player_abilities",Events.fields("game_mode",p.interactionManager.getGameMode().asString(),
            "invulnerable",abilities.invulnerable,"flying",abilities.flying,"allow_flying",abilities.allowFlying,
            "creative",abilities.creativeMode,"allow_modify_world",abilities.allowModifyWorld,
            "walk_speed",abilities.getWalkSpeed(),"fly_speed",abilities.getFlySpeed()));
        if(p.fishHook!=null&&!p.fishHook.isRemoved())out.add("fishing",FishingView.read(p.fishHook));
        return out;
    }
}
