package mc.runtime;

import com.google.gson.JsonObject;
import mc.contracts.WorldPacket;

public final class Queries {
    public static JsonObject read(Core c,WorldPacket packet,JsonObject args) {
        FrameSignals.validate(c,args);
        if(args.has("observation")&&args.getAsJsonObject("observation").has("rgb")&&
            (c.clock.pending!=null||c.clock.mode.equals("PLAY")))throw new IllegalArgumentException("OBSERVATION_UNAVAILABLE");
        var result=c.commands.ok();
        if(packet.getOperation().equals("GetEvents"))result.add("events",c.events.after(args.has("after")?args.get("after").getAsLong():0));
        FrameSignals.send(c,packet,result);return result;
    }
}
