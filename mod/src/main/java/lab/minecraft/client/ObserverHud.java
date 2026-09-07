package lab.minecraft.client;

import lab.minecraft.Json;
import net.fabricmc.fabric.api.client.rendering.v1.HudRenderCallback;
import net.minecraft.client.MinecraftClient;

public final class ObserverHud {
    public static void init(){HudRenderCallback.EVENT.register((draw,counter)->{
        var c=MinecraftClient.getInstance();var state=SyncState.current;var q=Capture.label;
        if(state==null||q==null)return;
        String hash=Json.str(q,"resource_hash","");
        String[] lines={"Episode "+Json.str(state,"episode_id",""),
            "Camera "+Json.str(q,"camera_id","")+" | Tick "+state.get("tick"),
            "World X -8..23 | Z -8..23 | Y -61..-54",
            "Pack "+hash.substring(0,Math.min(32,hash.length())),
            hash.length()>32?hash.substring(32):""};
        draw.fill(0,0,c.getWindow().getScaledWidth(),52,0xB0000000);
        for(int i=0;i<lines.length;i++)draw.drawTextWithShadow(c.textRenderer,lines[i],3,3+i*10,0xFFFFFF);
    });}
}
