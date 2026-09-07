package lab.minecraft.gametest;

import lab.minecraft.*;
import com.google.gson.JsonObject;
import java.util.*;
import java.nio.file.*;
import net.minecraft.server.world.ServerWorld;
import net.minecraft.util.math.BlockPos;

public final class ReferenceTrace {
    private static final List<JsonObject> frames=new ArrayList<>();
    private static long beginning,last;
    public static void begin(ServerWorld world,long start){
        frames.clear();last=-1;beginning=start;capture(world,start);
    }
    public static void capture(ServerWorld world,long start){
        if(world.getTime()==last)return;last=world.getTime();
        var blocks=new ArrayList<JsonObject>();
        for(int z=10;z<=18;z+=2)for(int x=-6;x<=1;x++)blocks.add(BlockSnapshot.get(world,new BlockPos(x,-60,z)));
        frames.add(Json.object(Map.of("relative_tick",world.getTime()-start,"tick",world.getTime(),"circuits",blocks,
            "updates",PendingUpdates.get(world,new BlockPos(-8,-61,9),new BlockPos(4,-54,20)))));
    }
    public static void save(){
        var result=Json.object(Map.of("hub_active",Hub.active!=null,"tick_controller",false,
            "trace",Map.of("start_tick",beginning,"frames",frames)));
        Path path=Path.of(System.getProperty("rl.reference.output","reference.json.gz"));
        try(var out=new java.util.zip.GZIPOutputStream(Files.newOutputStream(path))){
            out.write(result.toString().getBytes(java.nio.charset.StandardCharsets.UTF_8));
        }catch(Exception e){throw new RuntimeException(e);}
    }
}
