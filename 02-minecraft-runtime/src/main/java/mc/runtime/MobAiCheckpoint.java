package mc.runtime;

import mc.runtime.mixin.MobGoalsCheckpoint;
import net.minecraft.entity.LivingEntity;
import net.minecraft.entity.mob.MobEntity;
import net.minecraft.nbt.NbtCompound;

final class MobAiCheckpoint {
    static void write(LivingEntity entity,NbtCompound n) {
        if(!(entity instanceof MobEntity mob))return;
        var goals=(MobGoalsCheckpoint)mob;var ai=new NbtCompound();
        ai.put("goals",GoalCheckpoint.write(goals.goals()));ai.put("targets",GoalCheckpoint.write(goals.targets()));
        ai.put("controls",MobControlCheckpoint.write(mob));
        ai.putString("target",mob.getTarget()==null?"":mob.getTarget().getUuidAsString());n.put("native_ai",ai);
    }
    static void read(Core c,LivingEntity entity,NbtCompound n) {
        if(!(entity instanceof MobEntity mob)||!n.contains("native_ai"))return;
        var goals=(MobGoalsCheckpoint)mob;var ai=n.getCompound("native_ai");
        mob.setTarget((LivingEntity)GoalFields.entity(c,ai.getString("target")));
        GoalCheckpoint.read(c,goals.goals(),ai.getCompound("goals"));
        GoalCheckpoint.read(c,goals.targets(),ai.getCompound("targets"));
        if(ai.contains("controls"))MobControlCheckpoint.read(mob,ai.getCompound("controls"));
    }
}
