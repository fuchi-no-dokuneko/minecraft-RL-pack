package mc.runtime;

import net.minecraft.block.Blocks;
import net.minecraft.nbt.*;
import net.minecraft.registry.Registries;
import net.minecraft.util.math.*;
import com.google.gson.JsonObject;

final class ScheduleResetFixture {
    static final BlockPos DIRTY=new BlockPos(64,70,0),BASE=new BlockPos(80,70,0);
    static final ChunkPos EMPTY=new ChunkPos(20,20);
    static String key(long chunk){return "minecraft:overworld:"+chunk;}
    static String prepare(Core c) {
        mc.probe.RuntimeProbe.reset();var w=c.server.getOverworld();
        w.getChunk(EMPTY.x,EMPTY.z);c.terrain.schedules.capture(w,EMPTY.toLong());
        w.getChunk(4,0);c.terrain.schedules.capture(w,ChunkPos.toLong(4,0));
        w.setBlockState(DIRTY,Blocks.STONE.getDefaultState(),3);
        w.scheduleBlockTick(DIRTY,Blocks.STONE,4000);
        c.terrain.restoring=true;
        try {
            w.getChunk(5,0);
            ScheduledQueues.clear(w,new BlockBox(80,w.getBottomY(),0,95,w.getTopY()-1,15));
            w.setBlockState(BASE,Blocks.WATER.getDefaultState(),3);
            w.scheduleFluidTick(BASE,net.minecraft.fluid.Fluids.WATER,5);
        }
        finally{c.terrain.restoring=false;}
        c.terrain.schedules.chunks.remove(key(ChunkPos.toLong(5,0)));
        c.terrain.schedules.capture(w,ChunkPos.toLong(5,0));
        var fluids=c.terrain.schedules.chunks.get(key(ChunkPos.toLong(5,0))).getList("fluids",10);
        check(!fluids.isEmpty(),"BASELINE_FLUID_TICK_MISSING");
        return fluids.toString();
    }
    static boolean unloaded(Core c) {
        return !c.server.getOverworld().getChunkManager().isChunkLoaded(EMPTY.x,EMPTY.z);
    }
    static JsonObject verify(Core c,String baseline) {
        var w=c.server.getOverworld();check(unloaded(c),"PRISTINE_CHUNK_STILL_LOADED");
        var legacy=c.terrain.schedules.chunks.get(key(EMPTY.toLong())).copy();
        Reset.apply(c,new JsonObject());check(unloaded(c),"RESET_RELOADED_PRISTINE_CHUNK");
        check(w.getBlockState(DIRTY).isAir(),"DIRTY_TERRAIN_NOT_RESTORED");
        var dirty=TerrainTicks.capture(w,w.getBlockTickScheduler(),ChunkPos.toLong(4,0),Registries.BLOCK);
        check(dirty.isEmpty(),"NEW_BLOCK_TICK_SURVIVED_RESET");
        var fluids=TerrainTicks.capture(w,w.getFluidTickScheduler(),ChunkPos.toLong(5,0),Registries.FLUID);
        check(baseline.equals(fluids.toString()),"FLUIDS expected="+baseline+" actual="+fluids);
        legacy.remove("schedule_changed");var list=new NbtList();list.add(legacy);
        c.terrain.schedules.read(list);Reset.apply(c,new JsonObject());
        check(!unloaded(c),"LEGACY_CHECKPOINT_NOT_RESTORED_CONSERVATIVELY");
        return Events.fields("status","PASS","pristine_stays_unloaded",true,
            "dirty_block_ticks_cleared",true,"baseline_fluid_ticks",fluids.toString(),"legacy_restored",true);
    }
    static void check(boolean value,String message){if(!value)throw new IllegalStateException(message);}
}
