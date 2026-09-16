package mc.runtime;

import net.minecraft.server.world.ServerWorld;
import net.minecraft.world.GameRules;
import net.minecraft.network.packet.s2c.play.GameStateChangeS2CPacket;

public final class SceneWeather {
    public static void reset(ServerWorld world) {
        world.getGameRules().get(GameRules.DO_WEATHER_CYCLE).set(false,world.getServer());
        world.setWeather(0,0,false,false);world.setRainGradient(0);world.setThunderGradient(0);
        for(var reason:new GameStateChangeS2CPacket.Reason[]{GameStateChangeS2CPacket.RAIN_STOPPED,
            GameStateChangeS2CPacket.RAIN_GRADIENT_CHANGED,GameStateChangeS2CPacket.THUNDER_GRADIENT_CHANGED})
            world.getServer().getPlayerManager().sendToDimension(new GameStateChangeS2CPacket(reason,0),world.getRegistryKey());
        world.calculateAmbientDarkness();
    }
    public static com.google.gson.JsonObject read(ServerWorld w) {
        return Events.fields("raining",w.isRaining(),"thundering",w.isThundering(),
            "rain_gradient",w.getRainGradient(1),"thunder_gradient",w.getThunderGradient(1));
    }
}
