package lab.minecraft;

import com.google.gson.JsonObject;
import net.minecraft.block.Blocks;
import net.minecraft.util.math.BlockPos;
import net.minecraft.world.GameRules;

public final class SceneLayout {
    private static BlockPos pos(com.google.gson.JsonArray a){
        if(a.size()!=3)throw new IllegalArgumentException("INVALID_COORDINATES");
        var p=new BlockPos(a.get(0).getAsInt(),a.get(1).getAsInt(),a.get(2).getAsInt());
        if(p.getX()<-8||p.getX()>23||p.getZ()<-8||p.getZ()>23||p.getY()<-61||p.getY()>-54)
            throw new IllegalArgumentException("SCENE_COORDINATES_OUT_OF_BOUNDS");
        return p;
    }
    public static void build(Hub h,JsonObject config){
        SpawnRegions.load(config);SpawnLedger.totals.clear();
        h.world().setTimeOfDay(Json.num(config,"time_of_day",6000));
        for(var value:config.getAsJsonArray("buildings")){
            var b=value.getAsJsonObject();
            if(!Json.str(b,"template","").equals("house"))throw new IllegalArgumentException("UNKNOWN_TEMPLATE");
            SchematicIO.house(h,pos(b.getAsJsonArray("origin")));
        }
        var road=config.getAsJsonObject("road");
        for(var p:BlockPos.iterate(pos(road.getAsJsonArray("min")),pos(road.getAsJsonArray("max"))))
            h.world().setBlockState(p,Blocks.STONE.getDefaultState(),3);
        var red=config.getAsJsonObject("redstone");
        h.world().setBlockState(pos(red.getAsJsonArray("lamp")),Blocks.REDSTONE_LAMP.getDefaultState(),3);
        h.world().setBlockState(pos(red.getAsJsonArray("lever")),Blocks.LEVER.getDefaultState(),3);
        h.world().getGameRules().get(GameRules.RANDOM_TICK_SPEED).set(Json.num(config,"random_tick_speed",3),h.server);
        h.world().getGameRules().get(GameRules.DO_MOB_SPAWNING).set(config.has("natural_spawning")&&config.get("natural_spawning").getAsBoolean(),h.server);
    }
}
