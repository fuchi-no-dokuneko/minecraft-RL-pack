package mc.runtime;

import net.minecraft.block.Blocks;
import net.minecraft.block.entity.ChestBlockEntity;
import net.minecraft.item.*;
import net.minecraft.nbt.*;
import net.minecraft.util.math.BlockPos;
import java.nio.file.*;

final class NativeFaultBaseline {
    static final BlockPos POS=new BlockPos(80,100,0);
    static final String[] DIMS={"minecraft:overworld","minecraft:the_nether"};
    static final Path FILE=Path.of("native-fault-baseline.nbt");
    static void prepare(Core c) throws Exception {
        var baseline=new NbtCompound();c.terrain.restoring=true;
        try {
            for(String dim:DIMS) {
                var w=Dimensions.world(c,dim);w.setChunkForced(5,0,true);w.getChunk(POS);
                w.setBlockState(POS,Blocks.CHEST.getDefaultState(),3);
                ((ChestBlockEntity)w.getBlockEntity(POS)).setStack(0,new ItemStack(Items.DIAMOND,3));
                baseline.put(dim,TerrainCell.capture(w,POS).write());
            }
        }finally{c.terrain.restoring=false;}
        NbtIo.writeCompressed(baseline,FILE);c.server.saveAll(true,true,true);
        if(System.getProperty("mc.probe.event_failure.kind").equals("SOUL_PICKUP")) {
            var a=c.actors.all.values().stream().filter(v->v.species.equals("witch_r")).findFirst().orElseThrow();
            c.souls.spawn(a.entity.getWorld(),a.entity.getPos().add(0,.5,0),5,"NATIVE_FAULT_TEST");
        }
        Files.writeString(Path.of("native-fault-ready.json"),Events.fields("status","PASS").toString());
    }
    static void verify(Core c) throws Exception {
        var baseline=NbtIo.readCompressed(FILE,NbtSizeTracker.ofUnlimitedBytes());
        for(String dim:DIMS) {
            var actual=TerrainCell.capture(Dimensions.world(c,dim),POS).write();
            if(!baseline.getCompound(dim).equals(actual))
                throw new IllegalStateException("FAULT_SHUTDOWN_BASELINE_LOST "+dim+" "+actual);
        }
        if(!c.loadKind.equals("UNCLEAN_RESET"))throw new IllegalStateException(c.loadKind);
    }
}
