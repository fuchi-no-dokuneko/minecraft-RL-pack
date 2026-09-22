package mc.probe;

import mc.runtime.*;
import net.minecraft.server.network.ServerPlayerEntity;
import net.minecraft.block.*;
import net.minecraft.item.*;
import net.minecraft.util.*;
import net.minecraft.util.math.*;
import net.minecraft.util.hit.BlockHitResult;
import net.minecraft.network.packet.c2s.play.PlayerActionC2SPacket.Action;

final class PlayerBlockCases {
    static com.google.gson.JsonObject run(ServerPlayerEntity p,String kind) {
        var w=p.getServerWorld();var pos=p.getBlockPos().south();
        w.setBlockState(pos,Blocks.AIR.getDefaultState());w.setBlockState(pos.up(),Blocks.AIR.getDefaultState());
        var target=kind.equals("place")?pos.down():pos;
        if(kind.equals("break"))w.setBlockState(pos,Blocks.TORCH.getDefaultState());
        if(kind.equals("lever"))w.setBlockState(pos,Blocks.LEVER.getDefaultState());
        p.setStackInHand(Hand.MAIN_HAND,kind.equals("place")?new ItemStack(Items.COBBLESTONE,2):ItemStack.EMPTY);
        var c=RuntimeMod.active;var a=c.actors.find(p);
        String op=kind.equals("break")?"break_start":"interact_block";
        var args=Events.fields("operation_id",op,"x",target.getX(),"y",target.getY(),"z",target.getZ(),"face","UP");
        if(a!=null)PlayerItems.run(c,a,args);
        else if(kind.equals("break"))p.interactionManager.processBlockBreakingAction(target,Action.START_DESTROY_BLOCK,Direction.UP,w.getTopY(),0);
        else p.interactionManager.interactBlock(p,w,p.getMainHandStack(),Hand.MAIN_HAND,
            new BlockHitResult(Vec3d.ofCenter(target).add(0,.5,0),Direction.UP,target,false));
        var state=w.getBlockState(pos);
        if(kind.equals("place")&&!state.isOf(Blocks.COBBLESTONE)||kind.equals("break")&&!state.isAir()
            ||kind.equals("lever")&&!state.get(LeverBlock.POWERED))throw new IllegalStateException("BLOCK_RESULT "+kind+" "+state);
        return Events.fields("block",state.toString());
    }
}
