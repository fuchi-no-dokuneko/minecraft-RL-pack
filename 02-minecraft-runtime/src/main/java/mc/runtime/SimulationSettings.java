package mc.runtime;

public final class SimulationSettings {
    public static com.google.gson.JsonObject read(Core c) {
        var w=c.server.getOverworld();var b=w.getWorldBorder();
        return Events.fields("play_tick_rate",c.server.getTickManager().getTickRate(),
            "random_tick_speed",w.getGameRules().getInt(net.minecraft.world.GameRules.RANDOM_TICK_SPEED),
            "world_border",Events.fields("center_x",b.getCenterX(),"center_z",b.getCenterZ(),"size",b.getSize()));
    }
}
