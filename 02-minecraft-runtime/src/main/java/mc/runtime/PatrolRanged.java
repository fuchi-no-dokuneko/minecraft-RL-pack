package mc.runtime;

import net.minecraft.item.*;

public final class PatrolRanged {
    static boolean supported(ItemStack stack) {
        return stack.getItem() instanceof BowItem||stack.getItem() instanceof CrossbowItem;
    }
    public static void cancel(ActorState a) {
        if(a.entity.isUsingItem()&&supported(a.entity.getActiveItem()))a.entity.clearActiveItem();
    }
    public static boolean tick(Core c,ActorState a) {
        var p=(HumanPlayer)a.entity;var stack=p.getMainHandStack();
        if(!supported(stack))return false;
        boolean cross=stack.getItem() instanceof CrossbowItem;
        boolean charged=cross&&CrossbowItem.isCharged(stack);
        if(!charged&&p.getProjectileType(stack).isEmpty()){cancel(a);return false;}
        var target=a.patrol.target;var weapon=(RangedWeaponItem)stack.getItem();
        if(p.squaredDistanceTo(target)>weapon.getRange()*weapon.getRange()||!p.canSee(target)) {
            cancel(a);PatrolSystem.move(c,a,target.getPos());return true;
        }
        var delta=target.getPos().subtract(p.getPos());double horizontal=Math.hypot(delta.x,delta.z);
        double rise=target.getBodyY(.5)-p.getEyeY()+horizontal*horizontal/360;
        p.setPitch((float)-Math.toDegrees(Math.atan2(rise,horizontal)));
        a.patrol.pathStatus="RANGED_IN_RANGE";
        var before=ItemData.encode(c,stack);boolean fired=false;
        if(p.isUsingItem()) {
            int draw=cross?CrossbowItem.getPullTime(stack,p):20;
            if(p.getItemUseTime()>=draw){p.stopUsingItem();fired=!cross;}
        } else {
            ItemUse.run(c,a);fired=charged&&!CrossbowItem.isCharged(stack);
        }
        if(fired) {
            var enemy=c.actors.find(target);
            c.events.emit("PATROL_ATTACK",Events.fields("actor_uuid",a.id,
                "target_actor_uuid",enemy==null?null:enemy.id,"item",before,
                "attack_kind","ranged","distance",p.distanceTo(target)));
        }
        return true;
    }
}
