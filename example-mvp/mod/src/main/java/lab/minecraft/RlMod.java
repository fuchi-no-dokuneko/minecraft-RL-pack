package lab.minecraft;

import net.fabricmc.api.ModInitializer;
import net.fabricmc.fabric.api.event.lifecycle.v1.ServerLifecycleEvents;
import net.fabricmc.fabric.api.event.lifecycle.v1.ServerTickEvents;
import net.fabricmc.fabric.api.entity.event.v1.ServerLivingEntityEvents;
import org.slf4j.Logger;
import org.slf4j.LoggerFactory;

public final class RlMod implements ModInitializer {
    public static final Logger LOG = LoggerFactory.getLogger("minecraft-rl");
    @Override public void onInitialize() {
        Registry.init();
        ActorSync.init();NativeInput.init();ObserverPlayers.init();
        if(System.getProperty("fabric-api.gametest")!=null)lab.minecraft.gametest.ReferenceCase.init();
        LOG.info("Minecraft RL mod initialized");
        RpcServer rpc=new RpcServer();
        ServerLifecycleEvents.SERVER_STARTED.register(server -> {
            if(System.getProperty("fabric-api.gametest")!=null)return;
            try {Content.load();rpc.start(new Hub(server));}
            catch(Exception e){throw new RuntimeException("RL RPC startup failed",e);}
        });
        ServerLifecycleEvents.SERVER_STOPPING.register(server->{if(Hub.active!=null)StateStore.save(Hub.active);rpc.stop();});
        ServerTickEvents.START_WORLD_TICK.register(world->{if(Hub.active!=null && world==Hub.active.world())Hub.active.ticks.before();});
        ServerTickEvents.END_SERVER_TICK.register(server->{if(Hub.active!=null){Hub.active.ticks.after();ActorSync.send(Hub.active);}});
    }
}
