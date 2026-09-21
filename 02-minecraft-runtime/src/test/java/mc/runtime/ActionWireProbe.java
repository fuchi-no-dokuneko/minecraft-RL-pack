package mc.runtime;

import mc.contracts.StepRequest;
import java.nio.file.*;

public final class ActionWireProbe {
    public static void main(String[] args)throws Exception {
        var input=StepRequest.parseFrom(Files.readAllBytes(Path.of(args[0])));
        if(input.getActionsCount()!=1||input.getNTicks()!=10)throw new AssertionError("step shape");
        var frame=input.getActions(0);
        if(!frame.hasLook()||!frame.hasMove())throw new AssertionError("input presence");
        if(frame.getActorUuid().isEmpty()||frame.getActorSessionId().isEmpty())throw new AssertionError("actor identity");
        Files.write(Path.of(args[1]),input.toByteArray());
    }
}
