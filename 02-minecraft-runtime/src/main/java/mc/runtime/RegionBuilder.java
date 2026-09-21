package mc.runtime;

import com.google.gson.*;
import net.minecraft.util.math.*;
import net.minecraft.world.Heightmap;

public final class RegionBuilder {
    public record Data(JsonObject meta,JsonArray rows){}
    public static Data build(Core c,Region r,java.util.Set<String> fields) {
        if(r.area()>65536||r.ymin()< -64||r.ymax()>320)throw new IllegalArgumentException("CONFIG_INVALID");
        long volume=r.area()*(r.ymax()-r.ymin());
        if(volume>65536||r.ymin()< -64||r.ymax()>320)throw new IllegalArgumentException("CONFIG_INVALID");
        var w=c.server.getOverworld();
        for(int x=Math.floorDiv(r.xmin(),16);x<=Math.floorDiv(r.xmax()-1,16);x++)
            for(int z=Math.floorDiv(r.zmin(),16);z<=Math.floorDiv(r.zmax()-1,16);z++)
                if(!w.isChunkLoaded(ChunkPos.toLong(x,z)))throw new IllegalArgumentException("OBSERVATION_UNAVAILABLE");
        var rows=new JsonArray();
        for(int x=r.xmin();x<r.xmax();x++)for(int z=r.zmin();z<r.zmax();z++) {
            if(RegionFields.blocks(fields))for(int y=r.ymin();y<r.ymax();y++)BlockRecords.add(c,new BlockPos(x,y,z),rows);
            if(fields.contains("terrain")) {
                int y=w.getTopY(Heightmap.Type.WORLD_SURFACE,x,z);
                rows.add(Events.fields("kind","terrain","x",x,"z",z,"surface_y",y,"top_block",BlockRecords.state(w.getBlockState(new BlockPos(x,y-1,z)))));
            }
        }
        if(RegionFields.entities(fields))EntityRecords.add(c,r,rows);
        if(fields.contains("scheduled_updates"))ScheduledRecords.add(c,r,rows);
        var state=c.snapshot();if(fields.contains("module_state"))ModuleRecords.add(c,state,rows);
        var light=w.getChunkManager().getLightingProvider();
        var coverage=RegionFields.coverage(fields,LightingWork.of(light).pending(light));
        var gaps=new JsonArray();new java.util.TreeSet<>(fields).forEach(f->{
            if(!coverage.get(f).getAsString().equals("COMPLETE"))gaps.add(f);
        });
        var meta=Events.fields("region",r.json(),"coverage",coverage,"total_records",rows.size(),
            "gaps",gaps,"native_time",w.getTime());
        for(String key:new String[]{"world_uuid","incarnation","episode_id","tick","snapshot_id"})meta.add(key,state.get(key));
        return new Data(meta,rows);
    }
}
