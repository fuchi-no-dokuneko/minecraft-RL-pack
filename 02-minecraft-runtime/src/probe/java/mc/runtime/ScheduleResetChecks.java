package mc.runtime;

import com.google.gson.*;
import mc.runtime.mixin.*;
import net.minecraft.util.math.ChunkPos;
import net.minecraft.world.tick.*;

final class ScheduleResetChecks {
    static void save(Core c) {
        var w=c.server.getOverworld();c.terrain.restoring=true;
        try {
            w.getChunk(30,0);
            ScheduledQueues.clear(w,new net.minecraft.util.math.BlockBox(480,w.getBottomY(),0,495,w.getTopY()-1,15));
            var p=new net.minecraft.util.math.BlockPos(480,70,0);
            w.setBlockState(p,net.minecraft.block.Blocks.WATER.getDefaultState(),2);
            w.scheduleFluidTick(p,net.minecraft.fluid.Fluids.WATER,9);
        } finally {c.terrain.restoring=false;}
        c.terrain.schedules.chunks.remove(ScheduleResetFixture.key(ChunkPos.toLong(30,0)));
    }
    static JsonObject resumed(Core c) {
        var key=ScheduleResetFixture.key(ChunkPos.toLong(30,0));
        ScheduleResetFixture.check(!c.terrain.schedules.chunks.containsKey(key),"COLD_FIXTURE_HAS_BASELINE");
        ScheduleResetFixture.check(!c.server.getOverworld().getChunkManager().isChunkLoaded(30,0),"COLD_FIXTURE_LOADED");
        c.server.getOverworld().getChunk(30,0);
        var cold=c.terrain.schedules.chunks.get(key).getList("fluids",10);
        ScheduleResetFixture.check(!cold.isEmpty(),"COLD_LOAD_OMITS_PENDING_BASELINE");
        var w=c.server.getOverworld();w.getChunk(5,0);
        var queues=((ScheduledAccess<?>)w.getFluidTickScheduler()).schedulers();
        var pending=((ChunkScheduledAccess<?>)queues.get(ChunkPos.toLong(5,0))).pendingTicks();
        ScheduleResetFixture.check(pending!=null&&!pending.isEmpty(),"NO_DESERIALIZED_FLUID_TICKS");
        var rows=new JsonArray();
        ScheduledRecords.add(c,new Region("minecraft:overworld",80,w.getBottomY(),0,96,w.getTopY(),16),rows);
        ScheduleResetFixture.check(rows.asList().stream().anyMatch(r->r.getAsJsonObject().has("type_id")
            &&r.getAsJsonObject().get("type_id").getAsString().equals("minecraft:water")),"SNAPSHOT_OMITS_PENDING_FLUID");
        return Events.fields("pending_fluid_count",pending.size(),"snapshot_rows",rows,"cold_load_baseline",cold.toString());
    }
}
