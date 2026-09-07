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
        goalSelector.add(1,new SwimGoal(this){
            @Override public boolean canStart(){return data.controller.equals("BUILTIN")&&super.canStart();}
        });
    }
    @Override public void tick(){setAiDisabled(false);super.tick();}
    @Override public boolean damage(net.minecraft.entity.damage.DamageSource source,float amount){
        float before=getHealth();boolean result=super.damage(source,amount);
        if(Hub.active!=null&&!getWorld().isClient&&result)Hub.active.event("damage",java.util.Map.of(
            "actor_id",data.actor_id,"source",source.getName(),"amount",amount,"before",before,"after",getHealth()));
        return result;
    }
    @Override public void onDeath(net.minecraft.entity.damage.DamageSource source){
        if(!getWorld().isClient&&Hub.active!=null)Revival.death(Hub.active,this);
        super.onDeath(source);
    }
    @Override protected void dropInventory(){
        for(int i=0;i<inventory.size();i++){DropLedger.drop(this,inventory.get(i),"inventory",Integer.toString(i));inventory.set(i,net.minecraft.item.ItemStack.EMPTY);}
    }
    @Override protected void dropEquipment(net.minecraft.server.world.ServerWorld world,net.minecraft.entity.damage.DamageSource source,boolean player){
        for(var slot:EquipmentSlot.values()){DropLedger.drop(this,getEquippedStack(slot),"equipment",slot.getName());equipStack(slot,net.minecraft.item.ItemStack.EMPTY);}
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
