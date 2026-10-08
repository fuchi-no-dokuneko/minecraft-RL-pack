package mc.runtime;

import mc.runtime.mixin.BlockEventAccess;
import net.minecraft.nbt.*;
import net.minecraft.registry.Registries;
import net.minecraft.server.world.ServerWorld;
import net.minecraft.util.Identifier;
import net.minecraft.util.math.BlockPos;

final class TerrainEvents {
    final Core core;NbtList baseline=new NbtList();boolean captured;
    TerrainEvents(Core c){core=c;}
    void capture() {
        if(captured)return;captured=true;baseline=collect(true);core.recovery.changed();
        for(int i=0;i<baseline.size();i++) {
            var n=baseline.getCompound(i);
            TerrainReset.capture(Dimensions.world(core,n.getString("dimension")),BlockPos.fromLong(n.getLong("position")));
        }
    }
    NbtList collect(boolean outside) {
        var list=new NbtList();
        for(var world:core.server.getWorlds())for(var e:((BlockEventAccess)world).pendingBlockEvents()) {
            if(outside&&!TerrainReset.outside(world,e.pos()))continue;
            var n=new NbtCompound();n.putString("dimension",world.getRegistryKey().getValue().toString());
            n.putLong("position",e.pos().asLong());n.putString("block",Registries.BLOCK.getId(e.block()).toString());
            n.putInt("type",e.type());n.putInt("data",e.data());list.add(n);
        }
        return list;
    }
    void apply(NbtList list) {
        for(int i=0;i<list.size();i++) {
            var n=list.getCompound(i);var world=Dimensions.world(core,n.getString("dimension"));
            world.addSyncedBlockEvent(BlockPos.fromLong(n.getLong("position")),
                Registries.BLOCK.get(Identifier.of(n.getString("block"))),n.getInt("type"),n.getInt("data"));
        }
    }
    void restore() {
        if(captured) {
            for(var w:core.server.getWorlds())((BlockEventAccess)w).pendingBlockEvents().removeIf(e->TerrainReset.outside(w,e.pos()));
            apply(baseline);
        }
        baseline=new NbtList();captured=false;
    }
    void write(NbtCompound n) {
        n.putBoolean("events_captured",captured);n.put("event_baseline",baseline.copy());n.put("pending_events",collect(false));
    }
    void read(NbtCompound n) {
        captured=n.getBoolean("events_captured");baseline=n.getList("event_baseline",NbtElement.COMPOUND_TYPE).copy();
        for(var w:core.server.getWorlds())((BlockEventAccess)w).pendingBlockEvents().clear();
        apply(n.getList("pending_events",NbtElement.COMPOUND_TYPE));
    }
}
