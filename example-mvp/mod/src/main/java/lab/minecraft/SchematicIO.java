package lab.minecraft;

import com.sk89q.worldedit.WorldEdit;
import com.sk89q.worldedit.fabric.FabricAdapter;
import com.sk89q.worldedit.math.BlockVector3;
import com.sk89q.worldedit.extent.clipboard.io.BuiltInClipboardFormat;
import com.sk89q.worldedit.function.operation.Operations;
import com.sk89q.worldedit.session.ClipboardHolder;
import java.nio.file.*;
import net.minecraft.util.math.BlockPos;

public final class SchematicIO {
    public static void paste(Hub h,Path file,BlockPos origin)throws Exception{
        var format=BuiltInClipboardFormat.SPONGE_V3_SCHEMATIC;
        try(var reader=format.getReader(Files.newInputStream(file));
            var edit=WorldEdit.getInstance().newEditSession(FabricAdapter.adapt(h.world()))){
            var clipboard=reader.read();
            Operations.complete(new ClipboardHolder(clipboard).createPaste(edit)
                .to(BlockVector3.at(origin.getX(),origin.getY(),origin.getZ())).ignoreAirBlocks(false).build());
        }
    }
    public static void house(Hub h,BlockPos origin){
        long start=System.nanoTime();
        Path file=Path.of(System.getProperty("rl.assets","rl-assets"),"templates/house.schem");
        try{
            paste(h,file,origin);
            h.event("template_pasted",java.util.Map.of("template","house","x",origin.getX(),"y",origin.getY(),"z",origin.getZ(),
                "bytes",Files.size(file),"seconds",(System.nanoTime()-start)/1e9));
        }catch(Exception e){throw new IllegalArgumentException("SCHEMATIC_ERROR:"+e.getMessage(),e);}
    }
}
