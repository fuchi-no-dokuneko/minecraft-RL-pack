package mc.runtime;

import mc.runtime.mixin.*;
import net.minecraft.nbt.NbtCompound;
import net.minecraft.entity.Entity;

final class EntityRandomState {
    static void write(Entity entity,NbtCompound n) {
        var random=(RandomCheckpoint)entity.getRandom();
        var gaussian=(GaussianCheckpoint)random.gaussian();
        n.putLong("entity_random_seed",random.seed().get());
        n.putBoolean("entity_gaussian_cached",gaussian.cached());
        n.putDouble("entity_gaussian_next",gaussian.next());
    }
    static void read(Entity entity,NbtCompound n) {
        if(!n.contains("entity_random_seed"))return;
        var random=(RandomCheckpoint)entity.getRandom();
        var gaussian=(GaussianCheckpoint)random.gaussian();
        random.seed().set(n.getLong("entity_random_seed"));
        gaussian.cached(n.getBoolean("entity_gaussian_cached"));
        gaussian.next(n.getDouble("entity_gaussian_next"));
    }
}
