package mc.runtime;

import net.minecraft.util.math.*;
import java.util.*;

public final class Locations {
    public static boolean legal(Core c,Vec3d p) {
        if(p.x< -15.7||p.x>15.7||p.z< -15.7||p.z>15.7)return false;
        var w=c.server.getOverworld();var box=new Box(p.x-.3,p.y,p.z-.3,p.x+.3,p.y+1.99,p.z+.3);
        if(!w.getBlockCollisions(null,box).iterator().hasNext()&&
            !w.getBlockState(BlockPos.ofFloored(p.add(0,-.01,0))).isAir()) {
            return w.getOtherEntities(null,box,e->e.isAlive()&&e instanceof net.minecraft.entity.LivingEntity).isEmpty();
        }
        return false;
    }
    public static List<Vec3d> nearby(Core c,Vec3d center,double radius) {
        var result=new ArrayList<Vec3d>();int r=(int)Math.ceil(radius);
        for(int x=-r;x<=r;x++)for(int z=-r;z<=r;z++) {
            var p=new Vec3d(Math.floor(center.x)+x+.5,64,Math.floor(center.z)+z+.5);
            if(p.squaredDistanceTo(center)<=radius*radius&&legal(c,p))result.add(p);
        }
        result.sort(Comparator.comparingDouble((Vec3d p)->p.squaredDistanceTo(center))
            .thenComparingDouble(p->p.x).thenComparingDouble(p->p.y).thenComparingDouble(p->p.z));
        return result;
    }
}
