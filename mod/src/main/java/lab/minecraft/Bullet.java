package lab.minecraft;

import net.minecraft.entity.*;
import net.minecraft.entity.projectile.thrown.ThrownItemEntity;
import net.minecraft.item.Item;
import net.minecraft.world.World;
import net.minecraft.util.hit.*;
import net.minecraft.nbt.NbtCompound;
import java.util.Map;

public final class Bullet extends ThrownItemEntity {
    private double originX,originZ;
    private String faction="",actorId="";
    public Bullet(EntityType<? extends Bullet> type,World world){super(type,world);setNoGravity(true);}
    @Override protected Item getDefaultItem(){return Registry.AMMO;}
    public static void fire(Hub h,Actor source,Actor target){
        Bullet b=new Bullet(Registry.BULLET,h.world());b.setOwner(source);
        b.setPosition(source.getEyePos());b.originX=source.getX();b.originZ=source.getZ();
        b.faction=source.data.faction;b.actorId=source.data.actor_id;
        var direction=target.getPos().add(0,target.getHeight()*.5,0).subtract(b.getPos()).normalize().multiply(3);
        b.setVelocity(direction);h.world().spawnEntity(b);
        h.event("shot",Map.of("source",b.actorId,"target",target.data.actor_id,"projectile_uuid",b.getUuidAsString()));
    }
    @Override public void tick(){
        super.tick();if(!getWorld().isClient&&Math.hypot(getX()-originX,getZ()-originZ)>16)discard();
    }
    @Override protected void onEntityHit(EntityHitResult hit){
        if(getWorld().isClient)return;
        if(hit.getEntity() instanceof Actor target&&!target.data.faction.equals(faction)){
            target.timeUntilRegen=0;target.damage(getDamageSources().thrown(this,getOwner()),4);
            Hub.active.event("hit",Map.of("source",actorId,"target",target.data.actor_id,"health",target.getHealth(),"projectile_uuid",getUuidAsString()));
        }
    }
    @Override protected void onCollision(HitResult hit){super.onCollision(hit);if(!getWorld().isClient)discard();}
    @Override public void writeCustomDataToNbt(NbtCompound nbt){
        super.writeCustomDataToNbt(nbt);nbt.putDouble("origin_x",originX);nbt.putDouble("origin_z",originZ);nbt.putString("faction",faction);nbt.putString("actor_id",actorId);
    }
    @Override public void readCustomDataFromNbt(NbtCompound nbt){
        super.readCustomDataFromNbt(nbt);originX=nbt.getDouble("origin_x");originZ=nbt.getDouble("origin_z");faction=nbt.getString("faction");actorId=nbt.getString("actor_id");
    }
}
