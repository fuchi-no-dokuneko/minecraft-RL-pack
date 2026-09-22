package mc.runtime;

import net.minecraft.entity.projectile.thrown.PotionEntity;
import net.minecraft.item.*;
import net.minecraft.util.hit.HitResult;
import net.minecraft.util.math.BlockPos;
import net.minecraft.component.DataComponentTypes;
import net.minecraft.component.type.PotionContentsComponent;
import java.util.*;

public final class TrainingPotion extends PotionEntity {
    final Core core;
    final ActorState actor;
    final String kind,requestId;
    final int color;
    public TrainingPotion(Core core,ActorState actor,String kind,String requestId) {
        this(core,(net.minecraft.server.world.ServerWorld)actor.entity.getWorld(),actor,kind,requestId);
    }
    public TrainingPotion(Core core,net.minecraft.server.world.ServerWorld world,ActorState actor,String kind,String requestId) {
        super(world,actor.entity);this.core=core;this.actor=actor;this.kind=kind;this.requestId=requestId;
        color=switch(kind){case "COMMAND"->0x287be8;case "REVIVE"->0x38ed78;default->0xb749ee;};
        var stack=new ItemStack(Items.SPLASH_POTION);
        stack.set(DataComponentTypes.POTION_CONTENTS,new PotionContentsComponent(Optional.empty(),Optional.of(color),List.of()));
        setItem(stack);addCommandTag("mc_training_potion");
    }
    @Override protected void onCollision(HitResult hit) {
        if(getWorld().isClient||isRemoved())return;
        PotionImpact.apply(core,(net.minecraft.server.world.ServerWorld)getWorld(),actor,kind,hit.getPos(),requestId);
        getWorld().syncWorldEvent(2002,BlockPos.ofFloored(hit.getPos()),color);discard();
    }
}
