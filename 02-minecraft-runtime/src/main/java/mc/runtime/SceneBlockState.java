package mc.runtime;

import com.google.gson.JsonObject;
import net.minecraft.block.BlockState;
import net.minecraft.registry.Registries;
import net.minecraft.state.property.Property;
import net.minecraft.util.Identifier;

public final class SceneBlockState {
    public static BlockState read(JsonObject value) {
        var id=Identifier.of(value.get("block").getAsString());
        if(!Registries.BLOCK.containsId(id))throw new IllegalArgumentException("CONFIG_INVALID");
        var block=Registries.BLOCK.get(id);var state=block.getDefaultState();
        if(value.has("properties"))for(var entry:value.getAsJsonObject("properties").entrySet()) {
            var property=block.getStateManager().getProperty(entry.getKey());
            if(property==null)throw new IllegalArgumentException("CONFIG_INVALID");
            state=with(state,property,entry.getValue().getAsString());
        }
        return state;
    }
    static <T extends Comparable<T>> BlockState with(BlockState state,Property<T> property,String value) {
        return state.with(property,property.parse(value).orElseThrow(()->new IllegalArgumentException("CONFIG_INVALID")));
    }
}
