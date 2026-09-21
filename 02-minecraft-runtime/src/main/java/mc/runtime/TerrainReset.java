package mc.runtime;

import java.util.*;
import net.minecraft.nbt.*;
import net.minecraft.server.world.ServerWorld;
import net.minecraft.util.math.BlockPos;
import net.minecraft.world.World;

public final class TerrainReset {
    private final Core core;
    private final Map<String,TerrainCell> cells=new LinkedHashMap<>();
    boolean restoring;
    public TerrainReset(Core core) {this.core=core;}
    public static void capture(ServerWorld world,BlockPos pos) {
        var c=RuntimeMod.active;
        if(c==null||!c.ready||c.terrain.restoring||world.getServer()!=c.server||!c.server.isOnThread())return;
        if(world.getRegistryKey()==World.OVERWORLD&&pos.getX()>=-16&&pos.getX()<16
            &&pos.getZ()>=-16&&pos.getZ()<16&&pos.getY()>=58)return;
        String key=world.getRegistryKey().getValue()+":"+pos.asLong();
        c.terrain.cells.computeIfAbsent(key,k->TerrainCell.capture(world,pos));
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
