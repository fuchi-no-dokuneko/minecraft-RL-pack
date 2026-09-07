package lab.minecraft;

import net.minecraft.block.*;
import net.minecraft.block.entity.*;
import net.minecraft.nbt.NbtCompound;
import net.minecraft.registry.RegistryWrapper;
import net.minecraft.util.math.BlockPos;
import net.minecraft.world.World;
import java.util.Map;

public final class Turret extends BlockEntity {
    public int ammo=20,durability=100,range=8;
    public String faction="blue";
    public long ready=0;
    public Turret(BlockPos pos,BlockState state){super(Registry.TURRET_TYPE,pos,state);}
    public static void tick(World world,BlockPos pos,BlockState state,Turret turret){
        Hub h=Hub.active;if(h==null||h.tick()<turret.ready||turret.ammo<=0||turret.durability<=0)return;
        for(Actor a:h.actors()){
            if(a.data.faction.equals(turret.faction)||a.squaredDistanceTo(pos.toCenterPos())>turret.range*turret.range)continue;
            turret.ammo--;turret.durability--;turret.ready=h.tick()+10;
            h.event("turret_shot",Map.of("x",pos.getX(),"y",pos.getY(),"z",pos.getZ(),"target",a.data.actor_id,"ammo",turret.ammo));
            a.timeUntilRegen=0;a.damage(world.getDamageSources().generic(),2);
            h.event("turret_hit",Map.of("x",pos.getX(),"y",pos.getY(),"z",pos.getZ(),"target",a.data.actor_id));
            turret.markDirty();break;
        }
    }
    @Override protected void writeNbt(NbtCompound nbt,RegistryWrapper.WrapperLookup lookup){
        super.writeNbt(nbt,lookup);nbt.putInt("ammo",ammo);nbt.putInt("durability",durability);
        nbt.putInt("range",range);nbt.putString("faction",faction);nbt.putLong("ready",ready);
    }
    @Override protected void readNbt(NbtCompound nbt,RegistryWrapper.WrapperLookup lookup){
        super.readNbt(nbt,lookup);ammo=nbt.getInt("ammo");durability=nbt.getInt("durability");
        range=nbt.getInt("range");faction=nbt.getString("faction");ready=nbt.getLong("ready");
    }
}
