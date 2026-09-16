package lab.minecraft;

import com.google.gson.*;
import net.minecraft.item.*;
import net.minecraft.util.math.BlockPos;
import net.minecraft.nbt.NbtCompound;
import net.minecraft.component.DataComponentTypes;
import net.minecraft.component.type.NbtComponent;
import java.util.Map;

public final class ExtraFixtures {
    public static Object call(Hub h,JsonObject q){
        switch(Json.str(q,"op","")){
            case "trace_begin" -> {return TickTrace.begin(h);}
            case "trace_read" -> {return TickTrace.result();}
            case "script" -> {return ReplayScript.begin(h,q);}
            case "regulator" -> {
                var a=h.actor(Json.str(q,"actor_id","human"));var item=new ItemStack(Registry.REGULATOR);
                var n=new NbtCompound();n.putInt("multiplier",Json.num(q,"multiplier",2));n.putInt("duration_ticks",Json.num(q,"duration_ticks",40));
                if(q.has("region"))n.putString("region",q.get("region").getAsString());
                if(q.has("sources"))n.putString("sources",q.get("sources").toString());
                item.set(DataComponentTypes.CUSTOM_DATA,NbtComponent.of(n));a.inventory.set(7,item);return ActorSnapshot.get(a);
            }
            case "chest" -> {
                var chest=(net.minecraft.block.entity.ChestBlockEntity)h.world().getBlockEntity(new BlockPos(-4,-60,-4));
                chest.setStack(0,new ItemStack(Items.IRON_INGOT,7));chest.setStack(1,new ItemStack(Registry.AMMO,9));chest.markDirty();
                return BlockSnapshot.get(h,chest.getPos());
            }
            case "probe" -> {
                Scene.put(h,7,-60,2,q.get("blue").getAsBoolean()?net.minecraft.block.Blocks.BLUE_CONCRETE:net.minecraft.block.Blocks.RED_CONCRETE);
                return BlockSnapshot.get(h,new BlockPos(7,-60,2));
            }
            case "turret" -> {
                Scene.put(h,3,-60,7,Registry.TURRET);var t=(Turret)h.world().getBlockEntity(new BlockPos(3,-60,7));
                t.ammo=Json.num(q,"ammo",10);t.markDirty();return BlockSnapshot.get(h,t.getPos());
            }
            case "identified_gear" -> {
                var a=h.actor(Json.str(q,"actor_id","human"));var stack=new ItemStack(Registry.GUN);
                var nbt=new NbtCompound();nbt.putString("equipment_id",Json.str(q,"equipment_id","gear-1"));
                stack.set(DataComponentTypes.CUSTOM_DATA,NbtComponent.of(nbt));a.inventory.set(0,stack);
                return ActorSnapshot.get(a);
            }
            case "damage" -> {
                var a=h.actor(Json.str(q,"actor_id","monster"));a.timeUntilRegen=0;
                a.damage(h.world().getDamageSources().generic(),q.get("amount").getAsFloat());
                return Map.of("alive",a.isAlive(),"health",a.getHealth());
            }
            default -> {return WorldFixtures.call(h,q);}
        }
    }
}
