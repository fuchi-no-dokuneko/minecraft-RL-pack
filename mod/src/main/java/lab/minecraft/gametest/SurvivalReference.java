package lab.minecraft.gametest;

import lab.minecraft.Json;
import net.minecraft.test.TestContext;
import net.minecraft.world.GameMode;
import net.minecraft.item.*;
import net.minecraft.entity.*;
import net.minecraft.block.Blocks;
import net.minecraft.util.math.*;
import java.util.*;

public final class SurvivalReference {
    public static void run(TestContext c){
        var p=c.createMockPlayer(GameMode.SURVIVAL);
        var origin=c.getAbsolutePos(new BlockPos(1,2,1));p.setPosition(origin.toCenterPos());
        var out=new LinkedHashMap<String,Object>();
        out.putAll(CraftingReference.inspect(c,p));
        out.put("reference","Minecraft GameTest PlayerEntity with SURVIVAL mode");
        out.put("creative",p.isCreative());out.put("inventory_slots",p.getInventory().size());
        double x=p.getX();p.move(MovementType.SELF,new Vec3d(.25,0,0));out.put("move_delta",p.getX()-x);
        p.setOnGround(true);p.setVelocity(Vec3d.ZERO);p.jump();out.put("jump_velocity",p.getVelocity().y);
        p.getInventory().setStack(0,new ItemStack(Items.STONE,2));
        c.setBlockState(3,1,1,Blocks.STONE);
        c.useStackOnBlock(p,p.getInventory().getStack(0),new BlockPos(3,1,1),Direction.UP);
        out.put("placed",c.getBlockState(new BlockPos(3,2,1)).isOf(Blocks.STONE));
        out.put("blocks_remaining",p.getInventory().getStack(0).getCount());
        p.getInventory().setStack(0,ItemStack.EMPTY);
        float delta=Blocks.STONE.getDefaultState().calcBlockBreakingDelta(p,c.getWorld(),origin);
        out.put("bare_hand_stone_break_ticks",Math.ceil(1/delta));
        p.equipStack(EquipmentSlot.CHEST,new ItemStack(Items.LEATHER_CHESTPLATE));
        out.put("armor_equipped",p.getEquippedStack(EquipmentSlot.CHEST).isOf(Items.LEATHER_CHESTPLATE));
        p.setStackInHand(net.minecraft.util.Hand.MAIN_HAND,new ItemStack(Items.STICK));
        out.put("drop_created",p.dropItem(p.getMainHandStack().copy(),false,true)!=null);
        out.put("health",p.getHealth());p.damage(c.getWorld().getDamageSources().genericKill(),1000);out.put("death",!p.isAlive());
        if(p.isCreative()||!(boolean)out.get("placed")||!(boolean)out.get("death"))throw new AssertionError(out);
        ReferenceOutput.save("survival-reference.json.gz",out);c.complete();
    }
}
