package mc.runtime;

public final class RenderState {
    public static com.google.gson.JsonObject read(Core core) {
        return read(core.server.getOverworld());
    }
    public static com.google.gson.JsonObject read(net.minecraft.server.world.ServerWorld world) {
        return Events.fields("world_time",world.getTime(),"time_of_day",world.getTimeOfDay(),
            "rain",world.getRainGradient(1),"thunder",world.getThunderGradient(1));
    }
}
