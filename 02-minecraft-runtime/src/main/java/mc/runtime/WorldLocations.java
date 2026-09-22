package mc.runtime;

import net.minecraft.server.world.ServerWorld;
import net.minecraft.util.math.*;
import java.util.*;

public final class WorldLocations {
    public static boolean clear(ServerWorld world,Vec3d p,double width,double height) {
        var box=new Box(p.x-width/2,p.y,p.z-width/2,p.x+width/2,p.y+height,p.z+width/2);
        if(p.y<world.getBottomY()||p.y+height>world.getTopY()||!world.getWorldBorder().contains(box))return false;
        for(int x=(int)Math.floor(box.minX)>>4;x<=(int)Math.floor(box.maxX)>>4;x++)
            for(int z=(int)Math.floor(box.minZ)>>4;z<=(int)Math.floor(box.maxZ)>>4;z++)
                if(!world.getChunkManager().isChunkLoaded(x,z))return false;
        return !world.getBlockCollisions(null,box).iterator().hasNext()
            &&world.getOtherEntities(null,box,e->e.isAlive()&&e instanceof net.minecraft.entity.LivingEntity).isEmpty();
    }
    public static List<Vec3d> nearby(ServerWorld world,Vec3d center,double radius) {
        var result=new ArrayList<Vec3d>();int r=(int)Math.ceil(radius);
        for(int x=-r;x<=r;x++)for(int y=-r;y<=r;y++)for(int z=-r;z<=r;z++) {
            var p=new Vec3d(Math.floor(center.x)+x+.5,Math.floor(center.y)+y,Math.floor(center.z)+z+.5);
            if(p.squaredDistanceTo(center)>radius*radius||!clear(world,p,.6,1.99))continue;
            var below=BlockPos.ofFloored(p.add(0,-.01,0));
            if(!world.getBlockState(below).getCollisionShape(world,below).isEmpty())result.add(p);
        }
        result.sort(Comparator.comparingDouble((Vec3d p)->p.squaredDistanceTo(center))
            .thenComparingDouble(p->p.x).thenComparingDouble(p->p.y).thenComparingDouble(p->p.z));
        return result;
    }
}
