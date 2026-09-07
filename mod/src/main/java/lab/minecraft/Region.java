package lab.minecraft;

import com.google.gson.*;
import java.util.*;
import net.minecraft.util.math.BlockPos;
import net.minecraft.world.LightType;

public final class Region {
    private static final Map<String,RegionPage> snapshots=new LinkedHashMap<>();
    public static JsonObject get(Hub h,JsonObject q){
        if(q.has("fields"))for(var field:q.getAsJsonArray("fields"))
            if(!Content.snapshotFields().contains(field))throw new IllegalArgumentException("UNKNOWN_FIELD:"+field.getAsString());
        if(!h.server.getTickManager().isFrozen()||h.server.getTickManager().isStepping()||h.server.getTickManager().isSprinting())throw new IllegalArgumentException("NOT_FROZEN");
        int page=Json.num(q,"page",0),size=Json.num(q,"page_size",512);
        if(size<1||size>8192||page<0)throw new IllegalArgumentException("INVALID_PAGE");
        RegionPage snapshot;
        if(page==0 && !q.has("snapshot_id")){
            var min=q.getAsJsonArray("min");var max=q.getAsJsonArray("max");
            BlockPos lo=new BlockPos(min.get(0).getAsInt(),min.get(1).getAsInt(),min.get(2).getAsInt());
            BlockPos hi=new BlockPos(max.get(0).getAsInt(),max.get(1).getAsInt(),max.get(2).getAsInt());
            long volume=(long)(hi.getX()-lo.getX()+1)*(hi.getY()-lo.getY()+1)*(hi.getZ()-lo.getZ()+1);
            if(volume<1||volume>16384||lo.getY()<-64||hi.getY()>319||lo.getX()>hi.getX()||lo.getY()>hi.getY()||lo.getZ()>hi.getZ())throw new IllegalArgumentException("INVALID_BOUNDS");
            List<JsonObject> blocks=new ArrayList<>();
            for(var p:BlockPos.iterate(lo,hi)){
                if(!h.world().isChunkLoaded(p))throw new IllegalArgumentException("CHUNK_NOT_READY");
                blocks.add(BlockSnapshot.get(h,p));
            }
            snapshot=new RegionPage(UUID.randomUUID().toString(),h.tick(),List.copyOf(blocks),
                List.of(lo.getX(),lo.getY(),lo.getZ()),List.of(hi.getX(),hi.getY(),hi.getZ()),RegionState.get(h,lo,hi));
            snapshots.put(snapshot.id(),snapshot);
            if(snapshots.size()>16)snapshots.remove(snapshots.keySet().iterator().next());
        }else{
            snapshot=snapshots.get(Json.str(q,"snapshot_id",""));
            if(snapshot==null)throw new IllegalArgumentException("UNKNOWN_SNAPSHOT");
        }
        return snapshot.page(page,size);
    }
}
