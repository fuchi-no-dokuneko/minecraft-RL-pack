package mc.runtime;

import mc.runtime.mixin.ScheduledAccess;
import net.minecraft.nbt.*;
import net.minecraft.registry.Registries;
import net.minecraft.server.world.ServerWorld;
import net.minecraft.util.math.*;
import net.minecraft.world.World;
import java.util.*;

final class TerrainSchedules {
    static void install() {
        net.fabricmc.fabric.api.event.lifecycle.v1.ServerChunkEvents.CHUNK_LOAD.register((w,chunk)->{
            var c=RuntimeMod.active;if(c!=null)c.terrain.schedules.capture(w,chunk.getPos().toLong(),chunk);
        });
    }
    final Core core;final Map<String,NbtCompound> chunks=new LinkedHashMap<>();
    TerrainSchedules(Core c){core=c;}
    void capture() {
        for(var world:core.server.getWorlds())
            for(long key:((ScheduledAccess<?>)world.getBlockTickScheduler()).schedulers().keySet().toLongArray())capture(world,key);
    }
    void capture(ServerWorld world,long chunk) {
        capture(world,chunk,null);
    }
    void capture(ServerWorld world,long chunk,net.minecraft.world.chunk.WorldChunk loaded) {
        String dimension=world.getRegistryKey().getValue().toString(),key=dimension+":"+chunk;
        if(!core.ready||core.terrain.restoring||chunks.containsKey(key)
            ||!((ScheduledAccess<?>)world.getBlockTickScheduler()).schedulers().containsKey(chunk))return;
        var n=new NbtCompound();n.putString("dimension",dimension);n.putLong("chunk",chunk);
        n.putBoolean("schedule_changed",false);
        n.put("blocks",TerrainTicks.capture(world,world.getBlockTickScheduler(),chunk,Registries.BLOCK,loaded));
        n.put("fluids",TerrainTicks.capture(world,world.getFluidTickScheduler(),chunk,Registries.FLUID,loaded));chunks.put(key,n);
    }
    void restore() {
        for(var n:chunks.values()) {
            if(!TerrainScheduleChanges.needsRestore(n))continue;
            var w=Dimensions.world(core,n.getString("dimension"));var pos=new ChunkPos(n.getLong("chunk"));
            w.getChunk(pos.x,pos.z);
            int top=w.getRegistryKey()==World.OVERWORLD&&pos.x>=-1&&pos.x<=0&&pos.z>=-1&&pos.z<=0?57:w.getTopY()-1;
            var box=new BlockBox(pos.getStartX(),w.getBottomY(),pos.getStartZ(),pos.getEndX(),top,pos.getEndZ());
            ScheduledQueues.clear(w,box);
            TerrainTicks.restore(w,w.getBlockTickScheduler(),n.getList("blocks",NbtElement.COMPOUND_TYPE),Registries.BLOCK);
            TerrainTicks.restore(w,w.getFluidTickScheduler(),n.getList("fluids",NbtElement.COMPOUND_TYPE),Registries.FLUID);
        }
        chunks.clear();
    }
    NbtList write(){var out=new NbtList();chunks.values().forEach(n->out.add(n.copy()));return out;}
    void read(NbtList list) {
        chunks.clear();for(int i=0;i<list.size();i++) {
            var n=list.getCompound(i);chunks.put(n.getString("dimension")+":"+n.getLong("chunk"),n.copy());
        }
    }
}
