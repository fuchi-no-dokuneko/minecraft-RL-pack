package mc.probe.mixin;

import mc.runtime.*;
import com.google.gson.JsonObject;
import java.nio.file.*;
import org.spongepowered.asm.mixin.Mixin;
import org.spongepowered.asm.mixin.injection.*;
import org.spongepowered.asm.mixin.injection.callback.CallbackInfoReturnable;

/** Test-only failure of the real append, after game mutation. */
@Mixin(value=Events.class,remap=false)
public abstract class EventWriteFailure {
    @Inject(method="emit",at=@At("HEAD"))
    private void fail(String type,JsonObject payload,CallbackInfoReturnable<JsonObject> ci) {
        if(!Boolean.getBoolean("mc.probe.event_failure")||!Files.exists(Path.of("event-failure-arm"))
            ||!type.equals(System.getProperty("mc.probe.event_failure.kind")))return;
        try {
            Files.delete(Path.of("event-failure-arm"));
            NativeFaultFixture.mutate(RuntimeMod.active);
            Files.writeString(Path.of("event-failure-mutated.json"),RuntimeMod.active.snapshot().toString());
            var log=Path.of("domain-events.jsonl");
            if(Files.exists(log))Files.move(log,Path.of("domain-events.before-fault.jsonl"),StandardCopyOption.REPLACE_EXISTING);
            Files.createDirectory(log);
        }catch(Exception e){throw new IllegalStateException(e);}
    }
}
