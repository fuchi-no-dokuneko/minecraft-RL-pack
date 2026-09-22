package mc.probe;

import mc.runtime.*;
import net.minecraft.server.network.ServerPlayerEntity;
import net.minecraft.entity.*;
import net.minecraft.item.*;
import net.minecraft.block.Blocks;
import net.minecraft.util.Hand;
import java.util.*;

final class PlayerTimedFixture {
    static final String[] names={"bow","melee","shield","mining"};
    static final Map<ServerPlayerEntity,LivingEntity> targets=new LinkedHashMap<>();
    static String kind;
    static void reset(Core c,int index) {
        HungerFixture.reset(c,4);kind=names[index%4];targets.clear();
        for(var p:HungerFixture.players) {
            p.setYaw(0);p.setPitch(kind.equals("bow")?5:0);p.getRandom().setSeed(11);
            var a=c.actors.find(p);if(a!=null)c.randoms.get("projectile:"+a.id+":"+a.life).setSeed(11);
            var w=p.getServerWorld();var base=p.getBlockPos();
            for(int x=-2;x<=2;x++)for(int z=-2;z<=4;z++)for(int y=0;y<5;y++)
                w.setBlockState(base.add(x,y,z),Blocks.AIR.getDefaultState());
            Item item=switch(kind){case "bow"->Items.BOW;case "melee"->Items.IRON_SWORD;case "shield"->Items.SHIELD;default->Items.IRON_PICKAXE;};
            p.setStackInHand(Hand.MAIN_HAND,item.getDefaultStack());
            if(kind.equals("bow"))p.getInventory().setStack(1,new ItemStack(Items.ARROW,8));
            var cow=EntityType.COW.create(w);cow.setAiDisabled(true);
            cow.getAttributeInstance(net.minecraft.entity.attribute.EntityAttributes.GENERIC_MAX_HEALTH).setBaseValue(100);cow.setHealth(100);
            cow.refreshPositionAndAngles(p.getX(),64,p.getZ()+2,180,0);w.spawnEntity(cow);targets.put(p,cow);
            if(kind.equals("mining")){cow.discard();w.setBlockState(base.south(),Blocks.STONE.getDefaultState());}
        }
    }
    static void input(int tick) {
        for(var p:HungerFixture.players) {
            if(tick==1&&(kind.equals("bow")||kind.equals("shield")))PlayerTimedInput.use(p,"use_item");
            if(tick==26&&kind.equals("bow"))PlayerTimedInput.use(p,"stop_use");
            if(tick==21&&kind.equals("melee"))PlayerTimedInput.attack(p,targets.get(p));
            if(tick==8&&kind.equals("shield"))p.damage(p.getDamageSources().mobAttack(targets.get(p)),10);
            if(kind.equals("mining")&&(tick==1||tick==21))PlayerTimedInput.mine(p,tick==1);
        }
        HungerFixture.reference.playerTick();
    }
}
