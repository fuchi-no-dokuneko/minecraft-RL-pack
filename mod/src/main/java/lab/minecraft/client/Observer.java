package lab.minecraft.client;

import lab.minecraft.Registry;
import net.fabricmc.api.ClientModInitializer;
import net.fabricmc.fabric.api.client.rendering.v1.EntityRendererRegistry;
import net.fabricmc.fabric.api.client.event.lifecycle.v1.ClientTickEvents;
import net.fabricmc.fabric.api.client.rendering.v1.WorldRenderEvents;
import net.minecraft.client.MinecraftClient;

public final class Observer implements ClientModInitializer {
    @Override public void onInitializeClient(){
        EntityRendererRegistry.register(Registry.ACTOR,ActorRenderer::new);
        EntityRendererRegistry.register(Registry.BULLET,net.minecraft.client.render.entity.FlyingItemEntityRenderer::new);
        SyncState.init();
        ClientTickEvents.END_CLIENT_TICK.register(Capture::poll);
        WorldRenderEvents.END.register(context->Capture.frame(MinecraftClient.getInstance()));
    }
}
