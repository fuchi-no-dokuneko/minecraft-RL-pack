package mc.runtime;

import net.minecraft.block.Blocks;
import net.minecraft.block.entity.BlockEntity;
import net.minecraft.inventory.Inventory;
import net.minecraft.item.Items;
import net.minecraft.nbt.*;
import net.minecraft.server.world.ServerWorld;
import net.minecraft.util.math.BlockPos;
import net.minecraft.world.World;
import java.util.*;

public final class AutomationFixture {
    public static final BlockPos[] positions={new BlockPos(0,70,0),new BlockPos(4,70,0),new BlockPos(4,69,0),new BlockPos(0,70,4)};
    public static ServerWorld world;
    public static void load(Core c) {
        Reset.apply(c,new com.google.gson.JsonObject());world=c.server.getWorld(World.NETHER);
        c.terrain.restoring=true;
        world.setChunkForced(0,0,true);world.getChunk(0,0);
    }
    public static void create(Core c) {
        c.terrain.restoring=true;
        try {
            for(var p:positions) {
                if(world.getBlockEntity(p) instanceof Inventory old)old.clear();
                world.setBlockState(p,Blocks.AIR.getDefaultState(),2);
                world.setBlockState(p.down(),Blocks.STONE.getDefaultState(),2);
                world.getBlockTickScheduler().clearNextTicks(new net.minecraft.util.math.BlockBox(p));
            }
            world.setBlockState(positions[0],Blocks.FURNACE.getDefaultState(),2);
            world.setBlockState(positions[1],Blocks.HOPPER.getDefaultState(),2);
            world.setBlockState(positions[2],Blocks.CHEST.getDefaultState(),2);
            world.setBlockState(positions[3],Blocks.REPEATER.getDefaultState(),2);
            world.setBlockState(positions[3].south(),Blocks.AIR.getDefaultState(),2);
            world.setBlockState(positions[3].north(),Blocks.REDSTONE_BLOCK.getDefaultState(),2);
            var furnace=(Inventory)world.getBlockEntity(positions[0]);furnace.clear();
            furnace.setStack(0,new net.minecraft.item.ItemStack(Items.RAW_IRON,2));
            furnace.setStack(1,new net.minecraft.item.ItemStack(Items.COAL,4));
            var hopper=(Inventory)world.getBlockEntity(positions[1]);hopper.clear();
            hopper.setStack(0,new net.minecraft.item.ItemStack(Items.DIAMOND,5));
            ((Inventory)world.getBlockEntity(positions[2])).clear();
            world.scheduleBlockTick(positions[3],Blocks.REPEATER,5);
            if(Boolean.getBoolean("mc.probe.automation.events"))PistonFixture.build(world);
        } finally {c.terrain.restoring=false;}
    }
    public static List<NbtCompound> containers() {
        var result=new ArrayList<NbtCompound>();
        for(var p:Arrays.copyOf(positions,3)) {
            BlockEntity e=world.getBlockEntity(p);result.add(e.createNbtWithIdentifyingData(world.getRegistryManager()));
        }
        return result;
    }
}
