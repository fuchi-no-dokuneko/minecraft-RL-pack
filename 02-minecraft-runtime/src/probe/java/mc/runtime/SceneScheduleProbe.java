package mc.runtime;

import net.fabricmc.api.ModInitializer;
import net.fabricmc.fabric.api.event.lifecycle.v1.ServerTickEvents;
import net.minecraft.block.Blocks;
import net.minecraft.fluid.Fluids;
import net.minecraft.util.math.*;
import mc.runtime.mixin.BlockEventAccess;
import com.google.gson.JsonArray;
import java.nio.file.*;

public final class SceneScheduleProbe implements ModInitializer {
    boolean done;
    static final BlockPos WATER=new BlockPos(80,100,0),RED=new BlockPos(82,100,0),NOTE=new BlockPos(84,100,0);
    public void onInitialize() {
        if(!Boolean.getBoolean("mc.probe.scene_schedule"))return;
        ServerTickEvents.END_SERVER_TICK.register(s->{
            var c=RuntimeMod.active;if(done||c==null||!c.ready)return;done=true;
            String file="scene_schedule"+(Boolean.getBoolean("mc.probe.scene_schedule.save")?"-dirty":"-result")+".json";
            String result="{\"status\":\"PASS\"}";
            try{run(c);}catch(Exception e){e.printStackTrace();result=Events.fields("status","FAIL","error",e.toString()).toString();}
            try{Files.writeString(Path.of(file),result);}catch(Exception e){throw new IllegalStateException(e);}
        });
    }
    static void run(Core c) {
        var w=c.server.getOverworld();
        if(!Boolean.getBoolean("mc.probe.scene_schedule.resume")) {
            c.terrain.restoring=true;
            try {
                w.setBlockState(WATER,Blocks.WATER.getDefaultState(),2);
                w.setBlockState(RED,Blocks.REPEATER.getDefaultState(),2);
                w.setBlockState(NOTE,Blocks.NOTE_BLOCK.getDefaultState(),2);
                w.scheduleFluidTick(WATER,Fluids.WATER,10);w.scheduleBlockTick(RED,Blocks.REPEATER,10);
                w.addSyncedBlockEvent(NOTE,Blocks.NOTE_BLOCK,0,0);
            }finally{c.terrain.restoring=false;}
            c.terrain.schedules.capture(w,new ChunkPos(WATER).toLong());c.terrain.events.capture();
            var rows=new JsonArray();
            for(var p:new BlockPos[]{WATER,RED,NOTE})rows.add(Events.fields("x",p.getX(),"y",100,"z",0,"block","minecraft:stone"));
            Reset.apply(c,Events.fields("config",Events.fields("scene_blocks",rows)));
        }
        if(Boolean.getBoolean("mc.probe.scene_schedule.save"))return;
        Reset.apply(c,Events.fields("config",Events.fields("scene_blocks",new JsonArray())));
        if(!w.getFluidTickScheduler().isQueued(WATER,Fluids.WATER)||!w.getBlockTickScheduler().isQueued(RED,Blocks.REPEATER)
            ||((BlockEventAccess)w).pendingBlockEvents().stream().noneMatch(e->e.pos().equals(NOTE)))
            throw new IllegalStateException("OVERLAY_BASELINE_SCHEDULE_LOST");
    }
}
