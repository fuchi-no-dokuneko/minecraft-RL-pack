package mc.probe;

import mc.runtime.*;
import net.minecraft.server.network.ServerPlayerEntity;
import net.minecraft.entity.Entity;
import net.minecraft.util.Hand;
import net.minecraft.util.math.Direction;
import net.minecraft.network.packet.c2s.play.PlayerActionC2SPacket.Action;

final class PlayerTimedInput {
    static void use(ServerPlayerEntity p,String op) {
        var c=RuntimeMod.active;var a=c.actors.find(p);
        if(a!=null)PlayerItems.run(c,a,Events.fields("operation_id",op));
        else if(op.equals("stop_use"))p.stopUsingItem();
        else p.interactionManager.interactItem(p,p.getWorld(),p.getMainHandStack(),Hand.MAIN_HAND);
    }
    static void attack(ServerPlayerEntity p,Entity target) {
        var c=RuntimeMod.active;var a=c.actors.find(p);
        if(a==null)p.attack(target);else PlayerItems.run(c,a,Events.fields("operation_id","attack_entity","entity_uuid",target.getUuidAsString()));
    }
    static void mine(ServerPlayerEntity p,boolean start) {
        var c=RuntimeMod.active;var a=c.actors.find(p);var pos=p.getBlockPos().south();
        p.getWorld().getRandom().setSeed(11);c.randoms.get("block_loot").setSeed(11);c.randoms.get("item_velocity").setSeed(11);
        if(a==null)p.interactionManager.processBlockBreakingAction(pos,start?Action.START_DESTROY_BLOCK:Action.STOP_DESTROY_BLOCK,Direction.NORTH,p.getWorld().getTopY(),0);
        else PlayerItems.run(c,a,Events.fields("operation_id",start?"break_start":"break_stop","x",pos.getX(),"y",pos.getY(),"z",pos.getZ(),"face","NORTH"));
    }
}
