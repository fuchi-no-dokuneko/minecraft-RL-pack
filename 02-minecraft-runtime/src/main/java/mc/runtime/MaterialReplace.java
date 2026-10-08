package mc.runtime;

import com.google.gson.*;
import net.minecraft.block.BlockState;
import net.minecraft.registry.Registries;
import net.minecraft.state.property.Property;
import net.minecraft.util.Identifier;
import net.minecraft.util.math.BlockPos;
import java.util.*;

public final class MaterialReplace {
    public static JsonObject apply(Core c,JsonObject args) {
        if(c.clock.pending!=null||!c.clock.mode.equals("FROZEN"))throw new IllegalArgumentException("BUSY");
        var mapping=args.getAsJsonObject("mapping");if(mapping.isEmpty())bad();
        for(var e:mapping.entrySet())if(!Registries.BLOCK.containsId(Identifier.of(e.getKey()))||
            !Registries.BLOCK.containsId(Identifier.of(e.getValue().getAsString())))bad();
        var changes=new LinkedHashMap<BlockPos,BlockState>();var counts=new TreeMap<String,Integer>();
        var w=c.server.getOverworld();
        for(var p:Scene.structure) {
            var old=w.getBlockState(p);String id=Registries.BLOCK.getId(old.getBlock()).toString();
            if(!mapping.has(id))continue;
            var next=Registries.BLOCK.get(Identifier.of(mapping.get(id).getAsString())).getDefaultState();
            if(next.isAir())bad();
            for(var prop:old.getProperties()) {
                var target=next.getBlock().getStateManager().getProperty(prop.getName());
                if(target==null)bad();next=property(next,target,old.get(prop).toString());
            }
            changes.put(p,next);counts.merge(id,1,Integer::sum);
        }
        c.boundary.committed=true;changes.forEach((p,state)->w.setBlockState(p,state,3));
        var result=c.commands.ok();result.add("replaced",new Gson().toJsonTree(counts));
        result.addProperty("structure_total",Scene.structure.size());result.addProperty("applied_tick",c.clock.tick);
        c.events.emit("MATERIAL_REPLACED",Events.fields("mapping",mapping,"counts",counts));return result;
    }
    static <T extends Comparable<T>> BlockState property(BlockState state,Property<T> p,String value) {
        return state.with(p,p.parse(value).orElseThrow(()->new IllegalArgumentException("CONFIG_INVALID")));
    }
    static void bad(){throw new IllegalArgumentException("CONFIG_INVALID");}
}
