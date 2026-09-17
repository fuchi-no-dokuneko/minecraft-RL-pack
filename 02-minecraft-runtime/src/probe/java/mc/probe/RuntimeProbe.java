package mc.probe;

import mc.runtime.*;
import com.google.gson.JsonParser;
import mc.contracts.WorldPacket;

public final class RuntimeProbe {
    public static boolean ready(){return RuntimeMod.active!=null&&RuntimeMod.active.ready;}
    public static long tick(){return RuntimeMod.active.clock.tick;}
    public static void reset() {
        var c=RuntimeMod.active;
        Reset.apply(c,JsonParser.parseString("{\"scene\":\"gameplay\",\"actors\":[{\"key\":\"probe\",\"species\":\"witch_r\",\"x\":14,\"z\":14}]}").getAsJsonObject());
        c.actors.all.values().forEach(a->a.entity.discard());c.actors.all.clear();c.metrics.reset();
    }
    public static void start(String mode) {
        var c=RuntimeMod.active;c.clock.tick=0;
        if(mode.equals("PLAY")) {c.clock.mode="PLAY";c.server.getTickManager().setFrozen(false);}
        else {
            c.clock.accelerated=true;
            c.clock.step(WorldPacket.newBuilder().setOperation("Step").setBodyJson("{\"args\":{}}")
                .setIdentity(mc.contracts.Identity.newBuilder().setRequestId(java.util.UUID.randomUUID().toString())).build(),100);
        }
    }
    public static void pause(){RuntimeMod.active.clock.mode="FROZEN";}
}
