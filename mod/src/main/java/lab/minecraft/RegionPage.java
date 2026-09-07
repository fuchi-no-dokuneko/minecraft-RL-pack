package lab.minecraft;

import com.google.gson.*;
import java.util.*;
import java.security.MessageDigest;
import java.nio.charset.StandardCharsets;

public record RegionPage(String id,long tick,List<JsonObject> blocks,List<Integer> min,List<Integer> max) {
    public JsonObject page(int page,int size){
        long start=(long)page*size;
        if(start>blocks.size())throw new IllegalArgumentException("INVALID_PAGE");
        String hash;
        try{hash=HexFormat.of().formatHex(MessageDigest.getInstance("SHA-256").digest(
            Json.GSON.toJson(blocks).getBytes(StandardCharsets.UTF_8)));}
        catch(Exception e){throw new IllegalStateException(e);}
        return Json.object(Map.of("snapshot_id",id,"tick",tick,"total",blocks.size(),"page",page,
            "blocks",blocks.subList((int)start,Math.min((int)start+size,blocks.size())),
            "sha256",hash,"min",min,"max",max,
            "gaps",List.of("pending_block_ticks","pending_fluid_ticks","region_effects")));
    }
}
