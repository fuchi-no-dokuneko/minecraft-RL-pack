package mc.runtime;

import net.fabricmc.api.ModInitializer;
import net.fabricmc.fabric.api.event.lifecycle.v1.ServerTickEvents;
import net.minecraft.nbt.*;
import net.minecraft.block.Blocks;
import net.minecraft.util.math.BlockPos;
import java.nio.file.*;

/** Test-only probe: persist real chunk mutations before an external SIGKILL. */
public final class CrashUndoProbe implements ModInitializer {
    boolean done;
    static final BlockPos POS=new BlockPos(80,100,0);
    static final String[] DIMS={"minecraft:overworld","minecraft:the_nether"};
    public void onInitialize() {
        if(!Boolean.getBoolean("mc.probe.crash_undo"))return;
        ServerTickEvents.END_SERVER_TICK.register(s->{
            var c=RuntimeMod.active;if(done||c==null||!c.ready)return;done=true;
            try {run(c);}catch(Exception e) {
                e.printStackTrace();try{Files.writeString(Path.of("crash_undo-result.json"),
                    Events.fields("status","FAIL","error",e.toString()).toString());}
                catch(Exception fatal){throw new IllegalStateException(fatal);}
            }
        });
    }
    static void run(Core c) throws Exception {
        boolean save=Boolean.getBoolean("mc.probe.crash_undo.save");
        boolean mutate=Boolean.getBoolean("mc.probe.crash_undo.mutate");
        var baseline=Path.of("crash-undo-baseline.nbt");
        var expected=save?new NbtCompound():NbtIo.readCompressed(baseline,NbtSizeTracker.ofUnlimitedBytes());
        var actual=new NbtCompound();
        for(String dim:DIMS) {
            var w=Dimensions.world(c,dim);w.getChunk(POS);
            var state=NbtHelper.fromBlockState(w.getBlockState(POS));actual.put(dim,state);
            if(save)expected.put(dim,state);
            else if(!expected.getCompound(dim).equals(state))throw new IllegalStateException("BASELINE_MISMATCH "+dim+" "+state);
            if(mutate)w.setBlockState(POS,Blocks.GOLD_BLOCK.getDefaultState(),3);
        }
        if(save)NbtIo.writeCompressed(expected,baseline);
        if(mutate)c.server.saveAll(true,true,true);
        if(!save&&!mutate) {
            if(!c.loadKind.equals("UNCLEAN_RESET"))throw new IllegalStateException(c.loadKind);
            Reset.apply(c,new com.google.gson.JsonObject());
            for(String dim:DIMS)if(!expected.getCompound(dim).equals(NbtHelper.fromBlockState(Dimensions.world(c,dim).getBlockState(POS))))
                throw new IllegalStateException("RESET_MISMATCH "+dim);
        }
        Files.writeString(Path.of("crash_undo"+(save?"-dirty":"-result")+".json"),
            Events.fields("status","PASS","phase",save?"baseline":mutate?"persisted_edit":"recovery", "load_kind",c.loadKind,
                "actual",actual.toString(),"persisted",mutate,"incarnation",c.incarnation).toString());
    }
}
