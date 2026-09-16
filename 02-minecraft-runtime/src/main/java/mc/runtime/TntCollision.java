package mc.runtime;

import net.minecraft.entity.*;
import net.minecraft.entity.decoration.ArmorStandEntity;
import net.minecraft.util.math.*;
import net.minecraft.util.hit.*;
import net.minecraft.world.RaycastContext;

public final class TntCollision {
    public record Hit(Vec3d point,String kind,String target){}
    public static Hit first(TntShot shot,Vec3d from,Vec3d to) {
        var w=shot.getWorld();var end=to.add(to.subtract(from).normalize().multiply(1e-7));
        double limit=from.squaredDistanceTo(to)+1e-10;
        var block=w.raycast(new RaycastContext(from,end,RaycastContext.ShapeType.COLLIDER,
            RaycastContext.FluidHandling.NONE,shot));
        Hit nearest=block.getType()==HitResult.Type.MISS||from.squaredDistanceTo(block.getPos())>limit?null:new Hit(block.getPos(),"BLOCK",block.getBlockPos().toShortString());
        double distance=nearest==null?Double.POSITIVE_INFINITY:from.squaredDistanceTo(nearest.point);
        for(var entity:w.getOtherEntities(shot,new Box(from,to).expand(1),TntCollision::object)) {
            var box=entity.getBoundingBox();
            var point=box.contains(from)?java.util.Optional.of(from):box.raycast(from,end);
            if(point.isPresent()&&from.squaredDistanceTo(point.get())<=limit&&from.squaredDistanceTo(point.get())<distance) {
                distance=from.squaredDistanceTo(point.get());nearest=new Hit(point.get(),"ENTITY",entity.getUuidAsString());
            }
        }
        return nearest;
    }
    private static boolean object(Entity e) {
        return !e.isRemoved()&&(!(e instanceof LivingEntity)||e instanceof ArmorStandEntity);
    }
}
