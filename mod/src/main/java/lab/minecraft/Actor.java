package lab.minecraft;

import net.minecraft.entity.*;
import net.minecraft.entity.ai.goal.*;
import net.minecraft.entity.mob.PathAwareEntity;
import net.minecraft.entity.attribute.*;
import net.minecraft.nbt.NbtCompound;
import net.minecraft.world.World;

public class Actor extends PathAwareEntity {
    public final net.minecraft.util.collection.DefaultedList<net.minecraft.item.ItemStack> inventory=
        net.minecraft.util.collection.DefaultedList.ofSize(9,net.minecraft.item.ItemStack.EMPTY);
    public ActorData data = new ActorData();
    public Actor(EntityType<? extends PathAwareEntity> type, World world) {
        super(type, world);
        setPersistent();
    }
    public static DefaultAttributeContainer.Builder attributes() {
        return createMobAttributes().add(EntityAttributes.GENERIC_MAX_HEALTH,20)
            .add(EntityAttributes.GENERIC_MOVEMENT_SPEED,0.25)
            .add(EntityAttributes.GENERIC_ATTACK_DAMAGE,4)
            .add(EntityAttributes.GENERIC_FOLLOW_RANGE,16);
    }
    @Override protected void initGoals() {
        goalSelector.add(1,new SwimGoal(this));
        goalSelector.add(2,new WanderAroundFarGoal(this,0.6));
    }
    @Override public void tick() {
        setAiDisabled(!data.controller.equals("BUILTIN"));
        super.tick();
    }
    @Override public void writeCustomDataToNbt(NbtCompound nbt) {
        super.writeCustomDataToNbt(nbt);
        nbt.putString("rl_actor",Json.GSON.toJson(data));
        net.minecraft.inventory.Inventories.writeNbt(nbt,inventory,getRegistryManager());
    }
    @Override public void readCustomDataFromNbt(NbtCompound nbt) {
        super.readCustomDataFromNbt(nbt);
        if(nbt.contains("rl_actor")) data=Json.GSON.fromJson(nbt.getString("rl_actor"),ActorData.class);
        net.minecraft.inventory.Inventories.readNbt(nbt,inventory,getRegistryManager());
    }
}
