package mc.runtime;

import net.minecraft.entity.attribute.EntityAttributes;
import net.minecraft.entity.effect.StatusEffects;

/** Client movement inputs applied at the native player movement boundary. */
public final class HumanInput {
    public static void apply(HumanPlayer p,ActorState a) {
        double yaw=Math.toRadians(p.getYaw());
        double forward=-Math.sin(yaw)*a.dx+Math.cos(yaw)*a.dz;
        double side=Math.cos(yaw)*a.dx+Math.sin(yaw)*a.dz;
        // Invert keyboard diagonal normalization; vanilla travel normalizes it again.
        double peak=Math.max(Math.abs(forward),Math.abs(side));
        double keyboard=peak==0?0:Math.hypot(forward,side)/peak;
        float scale=p.isInSneakingPose()||p.isCrawling()
            ?(float)p.getAttributeValue(EntityAttributes.PLAYER_SNEAKING_SPEED):1;
        if(p.isUsingItem()&&!p.hasVehicle())scale*=.2f;
        p.forwardSpeed=(float)(forward*keyboard)*scale;
        p.sidewaysSpeed=(float)(side*keyboard)*scale;
        p.setJumping(a.jump);p.setSneaking(a.sneak);
        boolean walking=p.isSubmergedInWater()?p.forwardSpeed>1e-5:p.forwardSpeed>=.8f;
        boolean fuel=p.hasVehicle()||p.getHungerManager().getFoodLevel()>6||p.getAbilities().allowFlying;
        boolean vehicle=!p.hasVehicle()||p.getVehicle().canSprintAsVehicle()
            &&p.getVehicle().isLogicalSideForUpdatingMovement();
        p.setSprinting(a.sprint&&walking&&fuel&&vehicle&&!p.isUsingItem()
            &&!p.hasStatusEffect(StatusEffects.BLINDNESS)&&!p.isFallFlying()
            &&(!p.isTouchingWater()||p.isSubmergedInWater()));
        p.setMovementSpeed((float)p.getAttributeValue(EntityAttributes.GENERIC_MOVEMENT_SPEED));
    }
}
