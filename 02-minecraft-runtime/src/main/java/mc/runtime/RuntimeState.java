package mc.runtime;

import net.minecraft.world.PersistentState;
import net.minecraft.nbt.NbtCompound;
import net.minecraft.registry.RegistryWrapper;

public final class RuntimeState extends PersistentState {
    public NbtCompound data=new NbtCompound();
    public boolean clean;
    public static RuntimeState read(NbtCompound nbt,RegistryWrapper.WrapperLookup lookup) {
        var state=new RuntimeState();state.data=nbt.getCompound("state");state.clean=nbt.getBoolean("clean");return state;
    }
    public NbtCompound writeNbt(NbtCompound nbt,RegistryWrapper.WrapperLookup lookup) {
        nbt.put("state",data);nbt.putBoolean("clean",clean);return nbt;
    }
    public static Type<RuntimeState> type(){return new Type<>(RuntimeState::new,RuntimeState::read,null);}
}
