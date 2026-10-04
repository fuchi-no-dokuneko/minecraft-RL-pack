package mc.runtime;

import net.minecraft.util.math.*;
import java.util.*;

public final class Locations {
    public static boolean legal(Core c,Vec3d p) {
        return clear(c,p,.6,1.99)&&!c.server.getOverworld().getBlockState(BlockPos.ofFloored(p.add(0,-.01,0))).isAir();
    }
    public static boolean clear(Core c,Vec3d p,double width,double height) {
        var r=WorldSettings.region(c.rules,"world_region");
        if(p.x<r.xmin()+width/2||p.x>r.xmax()-width/2||p.z<r.zmin()+width/2||p.z>r.zmax()-width/2)return false;
        var w=c.server.getOverworld();var box=new Box(p.x-width/2,p.y,p.z-width/2,p.x+width/2,p.y+height,p.z+width/2);
        if(!w.getBlockCollisions(null,box).iterator().hasNext()) {
            return w.getOtherEntities(null,box,e->e.isAlive()&&e instanceof net.minecraft.entity.LivingEntity).isEmpty();
        }
        return false;
    }
    public static List<Vec3d> nearby(Core c,Vec3d center,double radius) {
        var result=new ArrayList<Vec3d>();int r=(int)Math.ceil(radius);
        for(int x=-r;x<=r;x++)for(int z=-r;z<=r;z++) {
            var p=new Vec3d(Math.floor(center.x)+x+.5,Math.floor(center.y),Math.floor(center.z)+z+.5);
            if(p.squaredDistanceTo(center)<=radius*radius&&legal(c,p))result.add(p);
        }
        result.sort(Comparator.comparingDouble((Vec3d p)->p.squaredDistanceTo(center))
            .thenComparingDouble(p->p.x).thenComparingDouble(p->p.y).thenComparingDouble(p->p.z));
        return result;
    }
}
