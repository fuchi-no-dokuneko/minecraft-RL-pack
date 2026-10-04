package mc.runtime;

import mc.content.Content;
import net.minecraft.util.Hand;

public final class ItemUse {
    public static void validate(Core c,ActorState a) {
        validate(c,a,Hand.MAIN_HAND);
    }
    public static void validate(Core c,ActorState a,Hand hand) {
        var item=a.entity.getStackInHand(hand);
        if(hand!=Hand.MAIN_HAND&&(item.isOf(Content.TNT_CANNON)||item.isOf(Content.SPAWN_REGULATOR)))
            throw new IllegalArgumentException("ACTION_UNSUPPORTED");
        if(item.isOf(Content.TNT_CANNON))TntCannon.validate(c,a);
        if(item.isOf(Content.SPAWN_REGULATOR))SpawnItem.validate(c,a);
    }
    public static String run(Core c,ActorState a) {
        return run(c,a,Hand.MAIN_HAND);
    }
    public static String run(Core c,ActorState a,Hand hand) {
        var p=(HumanPlayer)a.entity;var item=p.getStackInHand(hand);
        if(item.isOf(Content.TNT_CANNON))TntCannon.fire(c,a);
        else if(item.isOf(Content.SPAWN_REGULATOR))SpawnItem.use(c,a);
        else return p.interactionManager.interactItem(p,p.getWorld(),item,hand).toString();
        return "SUCCESS";
    }
}
