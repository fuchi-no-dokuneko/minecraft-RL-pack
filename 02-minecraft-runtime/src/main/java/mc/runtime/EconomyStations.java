package mc.runtime;

import com.google.gson.*;
import net.minecraft.block.Blocks;
import net.minecraft.util.math.*;
import net.minecraft.world.RaycastContext;
import net.minecraft.util.hit.HitResult;

public final class EconomyStations {
    public static final BlockPos BIRTH=new BlockPos(-5,64,-10),PURCHASE=new BlockPos(5,64,-10);
    public static JsonArray view(Core c) {
        var result=new JsonArray();if(!c.scene.equals("gameplay"))return result;
        var BIRTH=WorldSettings.shifted(c,EconomyStations.BIRTH);var PURCHASE=WorldSettings.shifted(c,EconomyStations.PURCHASE);
        result.add(Events.fields("kind","birth","block_pos",new int[]{BIRTH.getX(),BIRTH.getY(),BIRTH.getZ()},
            "cost",c.rules.integer("birth_soul_cost"),"actor_kind",c.rules.data.get("birth_actor_kind")));
        result.add(Events.fields("kind","purchase","block_pos",new int[]{PURCHASE.getX(),PURCHASE.getY(),PURCHASE.getZ()},
            "buckets",c.rules.data.get("purchase_buckets")));
        return result;
    }
    public static void build(Core c) {
        if(!c.scene.equals("gameplay"))return;
        var world=c.server.getOverworld();
        world.setBlockState(WorldSettings.shifted(c,BIRTH),Blocks.EMERALD_BLOCK.getDefaultState(),3);
        world.setBlockState(WorldSettings.shifted(c,PURCHASE),Blocks.LAPIS_BLOCK.getDefaultState(),3);
    }
    public static BlockPos check(Core c,ActorState a,JsonObject args,boolean birth) {
        if(!a.species.equals("human_r")||!(a.entity instanceof HumanPlayer player))
            throw new IllegalArgumentException("ACTOR_KIND_UNSUPPORTED");
        var p=args.getAsJsonArray("block_pos");if(p.size()!=3)throw new IllegalArgumentException("CONFIG_INVALID");
        for(var n:p)if(n.getAsDouble()%1!=0)throw new IllegalArgumentException("CONFIG_INVALID");
        var pos=new BlockPos(p.get(0).getAsInt(),p.get(1).getAsInt(),p.get(2).getAsInt());
        var expected=WorldSettings.shifted(c,birth?BIRTH:PURCHASE);
        if(!pos.equals(expected)||!c.scene.equals("gameplay")||
            !c.server.getOverworld().getBlockState(pos).isOf(birth?Blocks.EMERALD_BLOCK:Blocks.LAPIS_BLOCK))
            throw new IllegalArgumentException("CONFIG_INVALID");
        if(!player.canInteractWithBlockAt(pos,0))throw new IllegalArgumentException("OUT_OF_RANGE");
        var hit=c.server.getOverworld().raycast(new RaycastContext(player.getEyePos(),pos.toCenterPos(),
            RaycastContext.ShapeType.COLLIDER,RaycastContext.FluidHandling.NONE,player));
        if(hit.getType()!=HitResult.Type.BLOCK||!hit.getBlockPos().equals(pos))
            throw new IllegalArgumentException("OUT_OF_RANGE");
        return pos;
    }
}
