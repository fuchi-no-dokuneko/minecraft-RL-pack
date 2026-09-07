package lab.minecraft;

import com.google.gson.JsonObject;
import net.minecraft.block.*;
import net.minecraft.entity.attribute.EntityAttributes;
import net.minecraft.item.*;
import net.minecraft.util.math.BlockPos;
import java.util.Map;

public final class Fixtures {
    public static Object call(Hub h,JsonObject q){
        if(!h.server.getTickManager().isFrozen())throw new IllegalArgumentException("NOT_FROZEN");
        switch(Json.str(q,"op","")){
            case "schematic_export" -> {return WorldEditBridge.run(h,false);}
            case "schematic_import" -> {return WorldEditBridge.run(h,true);}
            case "circuits" -> {Circuits.build(h);return Map.of("built",5);}
            case "actor" -> {
                Actor a=h.actor(Json.str(q,"actor_id",""));
                if(q.has("fixed_target"))a.getAttributeInstance(EntityAttributes.GENERIC_KNOCKBACK_RESISTANCE).setBaseValue(1);
                if(q.has("health")){a.getAttributeInstance(EntityAttributes.GENERIC_MAX_HEALTH).setBaseValue(q.get("health").getAsDouble());a.setHealth(q.get("health").getAsFloat());}
                if(q.has("x"))a.refreshPositionAndAngles(q.get("x").getAsDouble(),-60,q.get("z").getAsDouble(),0,0);
                if(q.has("species")){a.data.species_id=q.get("species").getAsString();Content.abilities(a);}
                if(q.has("ammo")){a.data.ammo=q.get("ammo").getAsInt();a.inventory.set(1,new ItemStack(Registry.AMMO,a.data.ammo));}
                if(q.has("resources"))a.data.resources=q.get("resources").getAsInt();
                return ActorSnapshot.get(a);
            }
            case "materials" -> {
                Actor a=h.actor(Json.str(q,"actor_id","human"));
                a.equipStack(net.minecraft.entity.EquipmentSlot.MAINHAND,ItemStack.EMPTY);a.inventory.set(0,ItemStack.EMPTY);
                a.inventory.set(2,new ItemStack(Items.IRON_INGOT,2));
                a.inventory.set(3,new ItemStack(Items.STICK,1));
                a.inventory.set(4,new ItemStack(Items.STONE,10));
                a.inventory.set(1,new ItemStack(Registry.AMMO,20));return ActorSnapshot.get(a);
            }
            case "lever" -> {
                var p=new BlockPos(Json.num(q,"x",1),-60,Json.num(q,"z",9));
                var s=h.world().getBlockState(p);if(!(s.getBlock() instanceof LeverBlock))throw new IllegalArgumentException("NOT_LEVER");
                h.world().setBlockState(p,s.with(LeverBlock.POWERED,q.get("powered").getAsBoolean()),3);
                h.world().updateNeighbors(p,s.getBlock());h.world().updateNeighbors(p.down(),s.getBlock());
                return BlockSnapshot.get(h,p);
            }
            default -> {return ExtraFixtures.call(h,q);}
        }
    }
}
