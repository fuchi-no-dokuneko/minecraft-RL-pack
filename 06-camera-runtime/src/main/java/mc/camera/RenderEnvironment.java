package mc.camera;

import com.google.gson.JsonObject;
import net.minecraft.client.MinecraftClient;

public final class RenderEnvironment {
    public static JsonObject read(MinecraftClient client) {
        var world=client.world;var state=new JsonObject();
        state.addProperty("world_time",world.getTime());
        state.addProperty("time_of_day",world.getTimeOfDay());
        state.addProperty("rain",world.getRainGradient(1));
        state.addProperty("thunder",world.getThunderGradient(1));return state;
    }
    public static void apply(MinecraftClient client,JsonObject view) {
        if(!view.has("render_state"))return;
        if(view.has("frame_id")&&!view.has("render_state_before"))view.add("render_state_before",read(client));
        var state=view.getAsJsonObject("render_state");var world=client.world;
        world.setTime(state.get("world_time").getAsLong());
        world.setTimeOfDay(state.get("time_of_day").getAsLong());
        float rain=state.get("rain").getAsFloat();
        world.setRainGradient(rain);
        world.setThunderGradient(rain==0?0:state.get("thunder").getAsFloat()/rain);
    }
}
