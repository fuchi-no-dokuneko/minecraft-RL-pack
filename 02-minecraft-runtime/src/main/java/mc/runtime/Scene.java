package mc.runtime;

import net.minecraft.server.world.ServerWorld;
import net.minecraft.block.Blocks;
import net.minecraft.util.math.BlockPos;
import net.minecraft.world.GameRules;
import java.util.*;

public final class Scene {
    public static final Set<BlockPos> structure = new LinkedHashSet<>();
    public static void build(ServerWorld world) {
        SceneUpdates.clear(world);
        Readiness.baseline(world);
        world.getGameRules().get(GameRules.DO_MOB_SPAWNING).set(false,world.getServer());
        world.getGameRules().get(GameRules.DO_DAYLIGHT_CYCLE).set(false,world.getServer());
        SceneWeather.reset(world);
        var c=RuntimeMod.active;var r=WorldSettings.region(c.rules,"world_region");
        int ground=WorldSettings.ground(c.rules);var o=WorldSettings.origin(c.rules);
        WorldSettings.applyClock(c);world.setSpawnPos(new BlockPos(o.getX(),ground,r.zmin()+1),0);
        world.getWorldBorder().setCenter((r.xmin()+r.xmax())/2.0,(r.zmin()+r.zmax())/2.0);
        world.getWorldBorder().setSize(r.xmax()-r.xmin());
        for(var p:structure)world.setBlockState(p,Blocks.AIR.getDefaultState(),2);
        structure.clear();structure.addAll(TemplatePlacement.blocks(c.rules));
        var layers=c.rules.data.getAsJsonObject("foundation").getAsJsonArray("layers");
        var states=new ArrayList<net.minecraft.block.BlockState>();
        layers.forEach(layer->states.add(WorldSettings.block(layer.getAsString())));
        var cursor=new BlockPos.Mutable();
        for(int x=r.xmin();x<r.xmax();x++) for(int z=r.zmin();z<r.zmax();z++) {
            for(int y=world.getBottomY();y<world.getTopY();y++) {
                var block=y>=ground-6&&y<ground?states.get(y-ground+6):Blocks.AIR.getDefaultState();
                world.setBlockState(cursor.set(x,y,z),block,2);
            }
        }
        var material=WorldSettings.block(c.rules.data.getAsJsonObject("castle_template").get("material").getAsString());
        for(var pos:structure) world.setBlockState(pos,material,2);
        SceneUpdates.clear(world);
    }
}
