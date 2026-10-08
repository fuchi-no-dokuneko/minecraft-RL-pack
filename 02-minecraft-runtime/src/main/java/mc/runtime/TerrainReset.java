package mc.runtime;

import java.util.*;
import net.minecraft.nbt.*;
import net.minecraft.server.world.ServerWorld;
import net.minecraft.util.math.BlockPos;
import net.minecraft.world.World;

public final class TerrainReset {
    private final Core core;
    private final Map<String,TerrainCell> cells=new LinkedHashMap<>();
    final TerrainSchedules schedules;
    final TerrainEvents events;
    boolean restoring;
    public TerrainReset(Core core) {this.core=core;schedules=new TerrainSchedules(core);events=new TerrainEvents(core);}
    static boolean outside(ServerWorld world,BlockPos pos) {
        var r=WorldSettings.region(RuntimeMod.active.rules,"world_region");
        return world.getRegistryKey()!=World.OVERWORLD||pos.getX()<r.xmin()||pos.getX()>=r.xmax()
            ||pos.getZ()<r.zmin()||pos.getZ()>=r.zmax();
    }
    public static void container(net.minecraft.block.entity.BlockEntity entity) {
        if(!(entity.getWorld() instanceof ServerWorld world))return;
        var c=RuntimeMod.active;
        if(c==null||!c.ready||c.terrain.restoring)return;
        var pos=entity.getPos();capture(world,pos);
        for(var direction:net.minecraft.util.math.Direction.values()) {
            var adjacent=pos.offset(direction);
            if(world.getChunkManager().isChunkLoaded(adjacent.getX()>>4,adjacent.getZ()>>4)
                &&world.getBlockEntity(adjacent)!=null)capture(world,adjacent);
        }
    }
    public static void capture(ServerWorld world,BlockPos pos) {
        capture(world,pos,null);
    }
    static void capture(ServerWorld world,BlockPos pos,net.minecraft.world.chunk.WorldChunk loaded) {
        var c=RuntimeMod.active;
        if(c==null||!c.ready||c.terrain.restoring||world.getServer()!=c.server||!c.server.isOnThread())return;
        if(!outside(world,pos))return;
        String key=world.getRegistryKey().getValue()+":"+pos.asLong();
        c.terrain.cells.computeIfAbsent(key,k->{c.recovery.changed();
            return loaded==null?TerrainCell.capture(world,pos):TerrainCell.loaded(world,pos,loaded);});
    }
    void restore() {
        for(var cell:cells.values())cell.restore(core);
        cells.clear();
    }
    NbtList write() {
        var list=new NbtList();cells.values().forEach(cell->list.add(cell.write()));return list;
    }
    void read(NbtList list) {
        cells.clear();for(int i=0;i<list.size();i++) {
            var cell=TerrainCell.read(core,list.getCompound(i));cells.put(cell.key(),cell);
        }
    }
}
