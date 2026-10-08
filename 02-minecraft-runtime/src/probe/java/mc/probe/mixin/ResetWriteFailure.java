package mc.probe.mixin;

import mc.runtime.RuntimeMod;
import net.minecraft.util.WorldSavePath;
import java.nio.file.*;
import org.spongepowered.asm.mixin.Mixin;
import org.spongepowered.asm.mixin.injection.*;
import org.spongepowered.asm.mixin.injection.callback.CallbackInfo;

/** Fail the real final undo-file write after Reset has changed world state. */
@Mixin(targets="mc.runtime.RecoveryJournal",remap=false)
public abstract class ResetWriteFailure {
    @Inject(method="baseline",at=@At("HEAD"))
    private void inject(CallbackInfo ci) {
        var c=RuntimeMod.active;
        if(c==null||!c.ready||!Boolean.getBoolean("mc.probe.reset_failure")
            ||Boolean.getBoolean("mc.probe.reset_failure.resume"))return;
        try {Files.createDirectory(c.server.getSavePath(WorldSavePath.ROOT).resolve("data/mc_reset_undo.nbt.tmp"));}
        catch(Exception e){throw new IllegalStateException(e);}
    }
}
