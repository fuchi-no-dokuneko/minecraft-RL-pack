package mc.runtime;

import net.minecraft.nbt.*;
import net.minecraft.registry.Registries;
import net.minecraft.server.world.ServerWorld;
import net.minecraft.util.math.BlockPos;

/** An overlay owns its original block, contents, scheduled ticks and events. */
record SceneCell(TerrainCell cell,NbtCompound queues) {
    static SceneCell capture(Core c,ServerWorld w,BlockPos p) {
        var n=new NbtCompound();
        n.put("blocks",TerrainTicks.captureAt(w,w.getBlockTickScheduler(),p,Registries.BLOCK));
        n.put("fluids",TerrainTicks.captureAt(w,w.getFluidTickScheduler(),p,Registries.FLUID));
        var events=new NbtList();
        for(var item:c.terrain.events.collect(false)) {
            var e=(NbtCompound)item;
            if(e.getLong("position")==p.asLong()&&e.getString("dimension").equals(w.getRegistryKey().getValue().toString()))events.add(e.copy());
        }
        n.put("events",events);return new SceneCell(TerrainCell.capture(w,p),n);
    }
    NbtCompound write() {
        var n=cell.write();n.put("scene_queues",queues.copy());return n;
    }
    static SceneCell read(Core c,NbtCompound n){return new SceneCell(TerrainCell.read(c,n),n.getCompound("scene_queues").copy());}
    void restore(Core c) {
        cell.restore(c);var w=Dimensions.world(c,cell.dimension());
        TerrainTicks.restore(w,w.getBlockTickScheduler(),queues.getList("blocks",10),Registries.BLOCK);
        TerrainTicks.restore(w,w.getFluidTickScheduler(),queues.getList("fluids",10),Registries.FLUID);
        c.terrain.events.apply(queues.getList("events",10));
    }
}
