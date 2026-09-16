package mc.runtime;

import com.google.gson.JsonObject;
import java.util.*;

public final class Reset {
    public static void apply(Core core,JsonObject args) {
        if(core.clock.pending!=null)throw new IllegalArgumentException("BUSY");
        String scene=args.has("scene")?args.get("scene").getAsString():core.scene;
        if(!Set.of("castle_smoke","gameplay").contains(scene))throw new IllegalArgumentException("CONFIG_INVALID");
        long seed=args.has("seed")?args.get("seed").getAsLong():11;
        core.scene=scene;core.seed=seed;
        Scene.build(core.server.getOverworld());core.actors.reset();core.metrics.reset();
        core.episode=UUID.randomUUID().toString();core.clock.tick=0;
    }
}
