package mc.runtime;

public final class RenderState {
    public static com.google.gson.JsonObject read(Core core) {
        var world=core.server.getOverworld();
        return Events.fields("world_time",world.getTime(),"time_of_day",world.getTimeOfDay(),
            "rain",world.getRainGradient(1),"thunder",world.getThunderGradient(1));
    }
}
