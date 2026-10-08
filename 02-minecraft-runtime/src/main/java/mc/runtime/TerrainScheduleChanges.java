package mc.runtime;

import net.minecraft.nbt.*;
import net.minecraft.util.math.*;

public final class TerrainScheduleChanges {
    public static void scheduled(Object scheduler,BlockPos pos) {
        var c=RuntimeMod.active;
        if(c==null||!c.ready||c.terrain.restoring||!c.server.isOnThread())return;
        for(var w:c.server.getWorlds()) {
            if(scheduler!=w.getBlockTickScheduler()&&scheduler!=w.getFluidTickScheduler())continue;
            long chunk=ChunkPos.toLong(pos.getX()>>4,pos.getZ()>>4);
            c.terrain.schedules.capture(w,chunk);
            var n=c.terrain.schedules.chunks.get(w.getRegistryKey().getValue()+":"+chunk);
            if(n!=null){n.putBoolean("schedule_changed",true);c.recovery.changed();}
            return;
        }
    }
    static boolean needsRestore(NbtCompound n) {
        // Old checkpoints lack change tracking and must restore conservatively.
        return !n.contains("schedule_changed")||n.getBoolean("schedule_changed")
            ||!n.getList("blocks",NbtElement.COMPOUND_TYPE).isEmpty()
            ||!n.getList("fluids",NbtElement.COMPOUND_TYPE).isEmpty();
    }
}
