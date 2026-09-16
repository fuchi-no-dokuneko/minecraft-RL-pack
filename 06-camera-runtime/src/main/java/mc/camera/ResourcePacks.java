package mc.camera;

import net.fabricmc.fabric.api.resource.*;
import net.fabricmc.loader.api.FabricLoader;
import net.minecraft.client.MinecraftClient;
import net.minecraft.util.Identifier;
import java.util.*;
import java.util.concurrent.CompletableFuture;

public final class ResourcePacks {
    static final String TRAINING="mc_camera:training";
    static String requested="",active="",failure="";
    static CompletableFuture<Void> reload;
    public static long readyNs;
    public static void install() {
        ResourceManagerHelper.registerBuiltinResourcePack(Identifier.of(TRAINING),
            FabricLoader.getInstance().getModContainer("mc_camera").orElseThrow(),ResourcePackActivationType.NORMAL);
    }
    public static boolean ready(MinecraftClient client,String wanted) {
        if(reload!=null&&!reload.isDone())return false;
        if(!wanted.equals(requested)) {
            requested=wanted;active="";failure="";readyNs=0;
            var manager=client.getResourcePackManager();manager.scanPacks();
            if(!Set.of("vanilla","training").contains(wanted)||wanted.equals("training")&&manager.getProfile(TRAINING)==null) {
                failure="RESOURCE_PACK_UNAVAILABLE";return false;
            }
            var enabled=new ArrayList<String>();
            for(var profile:manager.getProfiles())if(profile.isRequired())enabled.add(profile.getId());
            enabled.remove("vanilla");enabled.addFirst("vanilla");
            if(wanted.equals("training"))enabled.add(TRAINING);
            if(new HashSet<>(manager.getEnabledIds()).equals(new HashSet<>(enabled)))reload=CompletableFuture.completedFuture(null);
            else {manager.setEnabledProfiles(enabled);reload=client.reloadResources();return false;}
        }
        if(!failure.isEmpty()||client.getOverlay()!=null)return false;
        try {
            if(reload!=null)reload.join();
            for(String path:List.of("block/gold_block","block/diamond_block","entity/witch")) {
                String source=client.getResourceManager().getResource(Identifier.of("minecraft","textures/"+path+".png")).orElseThrow().getPackId();
                if(wanted.equals("training")!=source.equals(TRAINING))throw new IllegalStateException("pack selection did not load: "+path);
            }
            if(!active.equals(wanted)){active=wanted;readyNs=System.nanoTime();}
            return true;
        }catch(Exception e){failure="RESOURCE_LOAD_FAILED: "+e.getMessage();return false;}
    }
}
