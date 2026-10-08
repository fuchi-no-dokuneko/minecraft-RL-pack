package mc.runtime;

import net.minecraft.nbt.*;
import net.minecraft.util.math.BlockPos;
import net.minecraft.block.Block;
import net.minecraft.registry.RegistryKeys;

public final class CheckpointScene {
    public static NbtList write() {
        var list=new NbtList();SceneEdits.previous.values().forEach(cell->list.add(cell.write()));return list;
    }
    public static void read(Core c,NbtList list) {
        for(int i=0;i<list.size();i++) {
            var n=list.getCompound(i).copy();
            if(!n.contains("dimension"))n.putString("dimension",Dimensions.OVERWORLD);
            var cell=SceneCell.read(c,n);SceneEdits.previous.put(cell.cell().position(),cell);
        }
    }
}
