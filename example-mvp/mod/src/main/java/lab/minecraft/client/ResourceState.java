package lab.minecraft.client;

import com.google.gson.JsonObject;
import lab.minecraft.Json;
import net.minecraft.client.MinecraftClient;
import java.nio.file.*;
import java.util.*;

public final class ResourceState {
    public static String active="",error="";
    public static long loadedAt=0;
    private static boolean loading;
    public static String ensure(MinecraftClient c,JsonObject q){
        String name=Json.str(q,"resource_pack","baseline");
        if(!Set.of("baseline","training").contains(name))return "UNKNOWN_RESOURCE_PACK";
        try{
            Path file=c.getResourcePackDir().resolve(name+".zip");
            String hash=HexFormat.of().formatHex(java.security.MessageDigest.getInstance("SHA-256").digest(Files.readAllBytes(file)));
            if(!hash.equals(Json.str(q,"resource_hash","")))return "RESOURCE_HASH_MISMATCH";
            if(active.equals(hash))return "OK";
            if(!error.isEmpty())return error;
            if(loading)return "RESOURCE_LOADING";
            var manager=c.getResourcePackManager();manager.scanPacks();
            String id="file/"+name+".zip";
            if(!manager.hasProfile(id))return "RESOURCE_PROFILE_MISSING";
            List<String> enabled=new ArrayList<>(manager.getEnabledIds());
            enabled.remove("file/baseline.zip");enabled.remove("file/training.zip");enabled.add(id);
            manager.setEnabledProfiles(enabled);loading=true;
            c.reloadResources().whenComplete((unused,failure)->c.execute(()->{
                loading=false;
                if(failure!=null)error="RESOURCE_LOAD_FAILED";
                else{active=hash;loadedAt=System.currentTimeMillis()*1000000L;}
            }));
            return "RESOURCE_LOADING";
        }catch(Exception e){return "RESOURCE_LOAD_FAILED";}
    }
}
