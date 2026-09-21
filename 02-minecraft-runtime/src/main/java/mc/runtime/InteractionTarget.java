package mc.runtime;

import com.google.gson.JsonObject;
import net.minecraft.util.math.BlockPos;
import net.minecraft.util.hit.*;
import net.minecraft.world.RaycastContext;

public final class InteractionTarget {
    public static BlockHitResult hit(HumanPlayer player,JsonObject args) {
        for(String k:java.util.List.of("x","y","z")) {
            double n=args.get(k).getAsDouble();
            if(!Double.isFinite(n)||n%1!=0||Math.abs(n)>30000000)throw new IllegalArgumentException("CONFIG_INVALID");
        }
        var pos=new BlockPos(args.get("x").getAsInt(),args.get("y").getAsInt(),args.get("z").getAsInt());
        var face=args.has("face")?net.minecraft.util.math.Direction.valueOf(args.get("face").getAsString()):net.minecraft.util.math.Direction.UP;
        var shape=player.getWorld().getBlockState(pos).getOutlineShape(player.getWorld(),pos);
        if(shape.isEmpty())throw new IllegalArgumentException("OUT_OF_RANGE");
        var eye=player.getEyePos();
        for(var part:shape.getBoundingBoxes()) {
            var box=part.offset(pos);
            var target=box.getCenter().add(face.getOffsetX()*(box.getLengthX()/2-1e-6),
                face.getOffsetY()*(box.getLengthY()/2-1e-6),face.getOffsetZ()*(box.getLengthZ()/2-1e-6));
            if(eye.distanceTo(target)>player.getBlockInteractionRange())continue;
            var hit=player.getWorld().raycast(new RaycastContext(eye,target,RaycastContext.ShapeType.OUTLINE,
                RaycastContext.FluidHandling.NONE,player));
            if(hit.getType()==HitResult.Type.BLOCK&&hit.getBlockPos().equals(pos))return hit;
        }
        throw new IllegalArgumentException("OUT_OF_RANGE");
    }
}
