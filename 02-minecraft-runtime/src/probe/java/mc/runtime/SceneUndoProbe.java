package mc.runtime;

import net.fabricmc.api.ModInitializer;
import net.fabricmc.fabric.api.event.lifecycle.v1.ServerTickEvents;
import net.minecraft.block.Blocks;
import net.minecraft.inventory.Inventory;
import net.minecraft.item.*;
import net.minecraft.nbt.*;
import net.minecraft.util.math.BlockPos;
import java.nio.file.*;

public final class SceneUndoProbe implements ModInitializer {
    boolean done;static final BlockPos POS=new BlockPos(80,100,0);
    public void onInitialize() {
        if(!Boolean.getBoolean("mc.probe.scene_undo"))return;
        ServerTickEvents.END_SERVER_TICK.register(s->{
            var c=RuntimeMod.active;if(done||c==null||!c.ready)return;done=true;
            String name="scene_undo"+(Boolean.getBoolean("mc.probe.scene_undo.save")?"-dirty":"-result")+".json";
            try {run(c);Files.writeString(Path.of(name),"{\"status\":\"PASS\"}");}
            catch(Exception e){e.printStackTrace();try{Files.writeString(Path.of(name),Events.fields("status","FAIL","error",e.toString()).toString());}catch(Exception f){throw new IllegalStateException(f);}}
        });
    }
    static void run(Core c) throws Exception {
        var w=c.server.getOverworld();var file=Path.of("scene-undo-original.nbt");
        boolean resume=Boolean.getBoolean("mc.probe.scene_undo.resume");
        if(!resume) {
            c.terrain.restoring=true;
            try {
                w.setBlockState(POS,Blocks.CHEST.getDefaultState(),3);
                var inv=(Inventory)w.getBlockEntity(POS);var sword=new ItemStack(Items.DIAMOND_SWORD);sword.setDamage(7);
                inv.setStack(0,sword);inv.setStack(1,new ItemStack(Items.APPLE,13));inv.markDirty();
            }finally{c.terrain.restoring=false;}
            NbtIo.writeCompressed(w.getBlockEntity(POS).createNbtWithIdentifyingData(w.getRegistryManager()),file);
            var blocks=new com.google.gson.JsonArray();blocks.add(Events.fields("x",80,"y",100,"z",0,"block","minecraft:stone"));
            Reset.apply(c,Events.fields("config",Events.fields("scene_blocks",blocks)));
        }
        if(Boolean.getBoolean("mc.probe.scene_undo.save"))return;
        Reset.apply(c,Events.fields("config",Events.fields("scene_blocks",new com.google.gson.JsonArray())));
        var entity=w.getBlockEntity(POS);
        var expected=NbtIo.readCompressed(file,NbtSizeTracker.ofUnlimitedBytes());
        if(entity==null||!expected.equals(entity.createNbtWithIdentifyingData(w.getRegistryManager())))
            throw new IllegalStateException("ORIGINAL_CONTAINER_NBT_LOST");
    }
}
