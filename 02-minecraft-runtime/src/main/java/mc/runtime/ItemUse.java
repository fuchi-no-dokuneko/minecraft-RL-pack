package mc.runtime;

import mc.content.Content;
import net.minecraft.util.Hand;

public final class ItemUse {
    public static void validate(Core c,ActorState a) {
        var item=a.entity.getMainHandStack();
        if(item.isOf(Content.TNT_CANNON))TntCannon.validate(c,a);
        if(item.isOf(Content.SPAWN_REGULATOR))SpawnItem.validate(c,a);
    }
    public static String run(Core c,ActorState a) {
        var p=(HumanPlayer)a.entity;var item=p.getMainHandStack();
        if(item.isOf(Content.TNT_CANNON))TntCannon.fire(c,a);
        else if(item.isOf(Content.SPAWN_REGULATOR))SpawnItem.use(c,a);
        else return p.interactionManager.interactItem(p,p.getWorld(),item,Hand.MAIN_HAND).toString();
        return "SUCCESS";
    }
}
