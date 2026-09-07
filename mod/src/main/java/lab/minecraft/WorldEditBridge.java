package lab.minecraft;

import com.sk89q.worldedit.WorldEdit;
import com.sk89q.worldedit.fabric.FabricAdapter;
import com.sk89q.worldedit.math.BlockVector3;
import com.sk89q.worldedit.regions.CuboidRegion;
import com.sk89q.worldedit.extent.clipboard.BlockArrayClipboard;
import com.sk89q.worldedit.extent.clipboard.io.BuiltInClipboardFormat;
import com.sk89q.worldedit.function.operation.*;
import com.sk89q.worldedit.session.ClipboardHolder;
import java.nio.file.*;
import java.util.Map;

public final class WorldEditBridge {
    public static Object run(Hub h,boolean restore){
        long start=System.nanoTime();
        Path file=Path.of(System.getProperty("rl.assets","rl-assets")).toAbsolutePath().getParent()
            .resolve("evidence/schematic/roundtrip-"+h.episode+".schem");
        try{
            var world=FabricAdapter.adapt(h.world());
            var low=BlockVector3.at(-5,-60,-5);var high=BlockVector3.at(0,-56,0);
            var format=BuiltInClipboardFormat.SPONGE_V3_SCHEMATIC;
            if(restore){
                SchematicIO.paste(h,file,new net.minecraft.util.math.BlockPos(-5,-60,-5));
            }else{
                var region=new CuboidRegion(world,low,high);
                var clipboard=new BlockArrayClipboard(region);clipboard.setOrigin(low);
                Operations.complete(new ForwardExtentCopy(world,region,clipboard,low));
                Files.createDirectories(file.getParent());
                try(var writer=format.getWriter(Files.newOutputStream(file))){writer.write(clipboard);}
            }
            return Map.of("file",file.toString(),"restore",restore,"format","Sponge v3",
                "bytes",Files.size(file),"seconds",(System.nanoTime()-start)/1e9);
        }catch(Exception e){throw new IllegalArgumentException("SCHEMATIC_ERROR:"+e.getMessage(),e);}
    }
}
