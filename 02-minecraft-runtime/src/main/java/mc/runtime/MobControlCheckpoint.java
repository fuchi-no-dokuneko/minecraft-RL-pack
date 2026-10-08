package mc.runtime;

import mc.runtime.mixin.*;
import java.util.*;
import net.minecraft.entity.mob.MobEntity;
import net.minecraft.nbt.NbtCompound;

final class MobControlCheckpoint {
    static Map<String,Object> parts(MobEntity mob) {
        return Map.of("navigation",mob.getNavigation(),"move",mob.getMoveControl(),
            "look",mob.getLookControl(),"jump",mob.getJumpControl(),"body",((MobGoalsCheckpoint)mob).body());
    }
    static NbtCompound write(MobEntity mob) {
        var n=new NbtCompound();parts(mob).forEach((name,value)->n.put(name,MotionFields.write(value)));
        n.put("path",PathCheckpoint.write(mob.getNavigation().getCurrentPath()));return n;
    }
    static void read(MobEntity mob,NbtCompound n) {
        parts(mob).forEach((name,value)->MotionFields.read(value,n.getCompound(name)));
        ((NavigationCheckpoint)mob.getNavigation()).path(PathCheckpoint.read(n.getCompound("path")));
    }
}
