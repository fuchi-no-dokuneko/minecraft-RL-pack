package mc.runtime;

import net.minecraft.nbt.NbtCompound;

/** Persist undo before Minecraft can persist the corresponding chunk mutation. */
public final class RecoveryJournal {
    final Core core;final RecoveryData data=new RecoveryData();boolean dirty;
    RecoveryJournal(Core c){core=c;}
    NbtCompound load(boolean clean,NbtCompound checkpoint) {
        var n=clean?checkpoint.copy():RecoveryFile.read(core,checkpoint);
        data.load(n);
        if(clean)RecoveryFile.write(core,data.snapshot());
        return n;
    }
    public void changed(){dirty=true;}
    void beforeReset(){data.capture(core);dirty=true;sync();}
    void baseline() {
        CheckpointConfig.write(core,data.value);dirty=true;sync();
    }
    public void sync() {
        if(!dirty)return;
        if(!core.server.isOnThread())throw new IllegalStateException("Recovery must run on server thread");
        data.capture(core);RecoveryFile.write(core,data.snapshot());dirty=false;
    }
    void restore(){data.restore(core);}
}
