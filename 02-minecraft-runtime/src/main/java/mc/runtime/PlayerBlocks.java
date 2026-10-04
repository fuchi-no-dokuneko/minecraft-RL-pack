package mc.runtime;

import com.google.gson.JsonObject;
import net.minecraft.util.Hand;
import net.minecraft.network.packet.c2s.play.PlayerActionC2SPacket.Action;

public final class PlayerBlocks {
    public static String run(HumanPlayer p,String op,JsonObject args) {
        var hit=InteractionTarget.hit(p,args);
        TerrainReset.capture(p.getServerWorld(),hit.getBlockPos());
        var hand=PlayerHand.read(args);
        if(op.equals("interact_block"))return p.interactionManager.interactBlock(p,p.getWorld(),p.getStackInHand(hand),hand,hit).toString();
        var action=switch(op) {
            case "break_start" -> Action.START_DESTROY_BLOCK;
            case "break_stop" -> Action.STOP_DESTROY_BLOCK;
            default -> Action.ABORT_DESTROY_BLOCK;
        };
        p.interactionManager.processBlockBreakingAction(hit.getBlockPos(),action,hit.getSide(),p.getWorld().getTopY(),0);
        return "SUBMITTED";
    }
}
