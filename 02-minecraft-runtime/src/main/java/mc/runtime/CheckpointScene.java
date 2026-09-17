package mc.runtime;

import net.minecraft.nbt.*;
import net.minecraft.util.math.BlockPos;
import net.minecraft.block.Block;
import net.minecraft.registry.RegistryKeys;

public final class CheckpointScene {
    public static NbtList write() {
        var list=new NbtList();SceneEdits.previous.forEach((p,state)->{
            var n=new NbtCompound();n.putLong("position",p.asLong());n.put("block",NbtHelper.fromBlockState(state));list.add(n);
        });return list;
    }
    public static void read(Core c,NbtList list) {
        var blocks=c.server.getRegistryManager().getWrapperOrThrow(RegistryKeys.BLOCK);
        for(int i=0;i<list.size();i++) {
            var n=list.getCompound(i);SceneEdits.previous.put(BlockPos.fromLong(n.getLong("position")),NbtHelper.toBlockState(blocks,n.getCompound("block")));
        }
    }
}
