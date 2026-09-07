package lab.minecraft;

import com.google.gson.*;
import java.util.*;
import net.minecraft.util.math.BlockPos;
import net.minecraft.world.LightType;

public final class Region {
    private static String id="";
    private static List<JsonObject> blocks=List.of();
    private static long tick;
    public static JsonObject get(Hub h,JsonObject q){
        if(!h.server.getTickManager().isFrozen())throw new IllegalArgumentException("NOT_FROZEN");
        int page=Json.num(q,"page",0),size=Json.num(q,"page_size",512);
        if(size<1||size>8192||page<0)throw new IllegalArgumentException("INVALID_PAGE");
        if(page==0){
            var min=q.getAsJsonArray("min");var max=q.getAsJsonArray("max");
            BlockPos lo=new BlockPos(min.get(0).getAsInt(),min.get(1).getAsInt(),min.get(2).getAsInt());
            BlockPos hi=new BlockPos(max.get(0).getAsInt(),max.get(1).getAsInt(),max.get(2).getAsInt());
            long volume=(long)(hi.getX()-lo.getX()+1)*(hi.getY()-lo.getY()+1)*(hi.getZ()-lo.getZ()+1);
            if(volume<1||volume>16384||lo.getY()<-64||hi.getY()>319)throw new IllegalArgumentException("INVALID_BOUNDS");
            blocks=new ArrayList<>();
            for(var p:BlockPos.iterate(lo,hi)){
                if(!h.world().isChunkLoaded(p))throw new IllegalArgumentException("CHUNK_NOT_READY");
                blocks.add(BlockSnapshot.get(h,p));
            }
            tick=h.tick();id=UUID.randomUUID().toString();
        }else if(!id.equals(Json.str(q,"snapshot_id","")))throw new IllegalArgumentException("UNKNOWN_SNAPSHOT");
        int start=page*size;if(start>blocks.size())throw new IllegalArgumentException("INVALID_PAGE");
        return Json.object(Map.of("snapshot_id",id,"tick",tick,"total",blocks.size(),"page",page,
            "blocks",blocks.subList(start,Math.min(start+size,blocks.size())),
            "gaps",List.of("pending_block_ticks","pending_fluid_ticks","custom_turrets","region_effects")));
    }
}
