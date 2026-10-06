package mc.runtime;

import com.google.gson.*;
import mc.runtime.mixin.*;
import net.minecraft.util.math.ChunkPos;
import net.minecraft.world.tick.*;

final class ScheduleResetChecks {
    static JsonObject resumed(Core c) {
        var w=c.server.getOverworld();w.getChunk(5,0);
        var queues=((ScheduledAccess<?>)w.getFluidTickScheduler()).schedulers();
        var pending=((ChunkScheduledAccess<?>)queues.get(ChunkPos.toLong(5,0))).pendingTicks();
        ScheduleResetFixture.check(pending!=null&&!pending.isEmpty(),"NO_DESERIALIZED_FLUID_TICKS");
        var rows=new JsonArray();
        ScheduledRecords.add(c,new Region("minecraft:overworld",80,w.getBottomY(),0,96,w.getTopY(),16),rows);
        ScheduleResetFixture.check(rows.asList().stream().anyMatch(r->r.getAsJsonObject().has("type_id")
            &&r.getAsJsonObject().get("type_id").getAsString().equals("minecraft:water")),"SNAPSHOT_OMITS_PENDING_FLUID");
        return Events.fields("pending_fluid_count",pending.size(),"snapshot_rows",rows);
    }
}
