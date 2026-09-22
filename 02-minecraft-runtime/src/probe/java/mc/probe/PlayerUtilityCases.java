package mc.probe;

import mc.runtime.*;
import net.minecraft.server.network.ServerPlayerEntity;
import net.minecraft.item.Items;
import net.minecraft.util.Hand;
import net.minecraft.stat.Stats;

final class PlayerUtilityCases {
    static com.google.gson.JsonObject fish(ServerPlayerEntity p) {
        var c=RuntimeMod.active;var a=c.actors.find(p);
        p.setStackInHand(Hand.MAIN_HAND,Items.FISHING_ROD.getDefaultStack());
        var stat=Stats.USED.getOrCreateStat(Items.FISHING_ROD);int before=p.getStatHandler().getStat(stat);
        for(int i=0;i<2;i++) {
            if(a==null)p.interactionManager.interactItem(p,p.getWorld(),p.getMainHandStack(),Hand.MAIN_HAND);
            else PlayerItems.run(c,a,Events.fields("operation_id","use_item"));
            if(i==0&&(p.fishHook==null||p.fishHook.getPlayerOwner()!=p)||i==1&&p.fishHook!=null)
                throw new IllegalStateException("FISHING_HOOK_LIFECYCLE");
        }
        return Events.fields("rod_uses",p.getStatHandler().getStat(stat)-before,"hook_removed",p.fishHook==null);
    }
}
