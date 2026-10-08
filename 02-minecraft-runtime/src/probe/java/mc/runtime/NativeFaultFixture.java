package mc.runtime;

import java.nio.file.*;

public final class NativeFaultFixture {
    static boolean checked;
    public static void mutate(Core c) {
        if(!Boolean.getBoolean("mc.probe.fault_undo"))return;
        for(String dim:NativeFaultBaseline.DIMS)Dimensions.world(c,dim).setBlockState(
            NativeFaultBaseline.POS,net.minecraft.block.Blocks.GOLD_BLOCK.getDefaultState(),3);
        if(!c.recovery.dirty)throw new IllegalStateException("Expected unflushed undo");
    }
    static void tick(Core c) {
        var arm=Path.of("native-fault-prepare");
        boolean resume=Boolean.getBoolean("mc.probe.event_failure.resume")&&Files.exists(NativeFaultBaseline.FILE);
        if(!Files.exists(arm)&&(!resume||checked))return;
        String output=resume?"native-fault-restored.json":"native-fault-ready.json";
        try {
            if(resume){checked=true;NativeFaultBaseline.verify(c);}
            else {Files.delete(arm);NativeFaultBaseline.prepare(c);return;}
            Files.writeString(Path.of(output),Events.fields("status","PASS","load_kind",c.loadKind).toString());
        }catch(Exception error) {
            error.printStackTrace();
            try{Files.writeString(Path.of(output),Events.fields("status","FAIL","error",error.toString()).toString());}
            catch(Exception fatal){throw new IllegalStateException(fatal);}
        }
    }
}
