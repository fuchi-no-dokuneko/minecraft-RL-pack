package mc.probe;

import com.google.gson.Gson;
import net.minecraft.block.BlockState;
import net.minecraft.block.entity.*;
import net.minecraft.registry.Registries;
import net.minecraft.server.world.ServerWorld;
import net.minecraft.util.math.*;
import java.nio.file.*;
import java.util.*;

public final class Trace {
    public static boolean recording;
    public static String file="trace.jsonl";
    public static final List<Object> events=new ArrayList<>();
    static final Gson gson=new Gson();
    public static Map<String,Object> state(BlockState s) {
        var properties=new TreeMap<String,String>();s.getEntries().forEach((p,v)->properties.put(p.getName(),v.toString()));
        return Map.of("block",Registries.BLOCK.getId(s.getBlock()).toString(),"properties",properties);
    }
    public static void row(ServerWorld world,int tick) {
        var circuits=new LinkedHashMap<String,Object>();
        for(int r=0;r<6;r++) {
            var blocks=new ArrayList<Object>();
            for(int x=-12;x<=-7;x++) {
                var p=Circuits.pos(r,x);var s=world.getBlockState(p);var record=new LinkedHashMap<String,Object>();
                record.put("position",List.of(p.getX(),p.getY(),p.getZ()));record.put("state",state(s));
                var power=new ArrayList<Integer>();for(var d:Direction.values())power.add(s.getWeakRedstonePower(world,p,d));
                record.put("emitted",power);record.put("received",world.getReceivedRedstonePower(p));
                var be=world.getBlockEntity(p);
                if(be instanceof ComparatorBlockEntity c)record.put("comparator_output",c.getOutputSignal());
                if(be instanceof PistonBlockEntity piston)record.put("piston_progress",piston.getProgress(1));
                blocks.add(record);
            }
            circuits.put(Circuits.NAMES.get(r),blocks);
        }
        write(file,gson.toJson(Map.of("tick",tick,"circuits",circuits,"events",events,"scheduled",QueueTrace.read(world)))+"\n",true);events.clear();
    }
    public static void write(String file,String text,boolean append) {
        try{Files.writeString(Path.of(file),text,StandardOpenOption.CREATE,append?StandardOpenOption.APPEND:StandardOpenOption.TRUNCATE_EXISTING);}
        catch(java.io.IOException e){throw new IllegalStateException(e);}
    }
}
