package mc.runtime;
import com.google.gson.JsonObject;

public final class ModeConfig {
    public static void apply(Core core,JsonObject args) {
        if(core.clock.pending!=null)throw new IllegalArgumentException("BUSY");
        if(args.size()!=1||!args.has("mode"))throw new IllegalArgumentException("CONFIG_INVALID");
        String mode=args.get("mode").getAsString();
        if(!java.util.Set.of("FROZEN","PLAY","SPRINT").contains(mode))
            throw new IllegalArgumentException("CONFIG_INVALID");
        core.clock.accelerated=mode.equals("SPRINT");
        core.clock.mode=mode.equals("SPRINT")?"FROZEN":mode;
        core.server.getTickManager().setFrozen(!mode.equals("PLAY"));
    }
}
