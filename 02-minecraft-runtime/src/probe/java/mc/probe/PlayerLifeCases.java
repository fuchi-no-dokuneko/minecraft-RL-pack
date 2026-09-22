package mc.probe;

import mc.runtime.*;
import net.minecraft.server.network.ServerPlayerEntity;
import net.minecraft.block.*;
import net.minecraft.block.enums.BedPart;
import net.minecraft.entity.Entity;
import net.minecraft.util.math.Direction;
import net.minecraft.util.Identifier;

final class PlayerLifeCases {
    static void sleep(ServerPlayerEntity p) {
        var w=p.getServerWorld();w.setTimeOfDay(18000);w.calculateAmbientDarkness();var pos=p.getBlockPos().south();
        var bed=Blocks.RED_BED.getDefaultState().with(BedBlock.FACING,Direction.SOUTH);
        w.setBlockState(pos,bed.with(BedBlock.PART,BedPart.FOOT));
        w.setBlockState(pos.south(),bed.with(BedBlock.PART,BedPart.HEAD));
        var result=p.trySleep(pos);if(!p.isSleeping())throw new IllegalStateException("SLEEP_FAILED "+result);
        var c=RuntimeMod.active;var a=c.actors.find(p);
        if(a==null)p.wakeUp(false,true);else PlayerItems.run(c,a,Events.fields("operation_id","wake_up"));
        if(p.isSleeping())throw new IllegalStateException("WAKE_FAILED");
    }
    static ServerPlayerEntity respawn(ServerPlayerEntity p) {
        var c=RuntimeMod.active;var a=c.actors.find(p);
        var entry=c.server.getAdvancementLoader().get(Identifier.ofVanilla("story/root"));
        for(String criterion:entry.value().criteria().keySet())p.getAdvancementTracker().grantCriterion(entry,criterion);
        p.damage(p.getDamageSources().genericKill(),1000);
        if(p.isAlive())throw new IllegalStateException("NOT_DEAD");
        if(a==null) {
            p=c.server.getPlayerManager().respawnPlayer(p,false,Entity.RemovalReason.KILLED);
            p.networkHandler.player=p;HungerFixture.reference=p;
        }else {HumanLife.respawn(c,a);p=(HumanPlayer)a.entity;}
        if(!p.getAdvancementTracker().getProgress(entry).isDone())throw new IllegalStateException("ADVANCEMENT_LOST");
        return p;
    }
}
