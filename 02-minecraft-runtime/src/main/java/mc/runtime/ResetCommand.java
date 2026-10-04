package mc.runtime;

import com.google.gson.JsonObject;
import mc.contracts.WorldPacket;

public final class ResetCommand {
    private static WorldPacket pending;
    public static boolean busy(){return pending!=null;}
    public static void run(Core c,WorldPacket packet,JsonObject args) {
        Reset.apply(c,args);pending=packet;
    }
    public static void tick(Core c) {
        boolean lighting=false;
        for(var world:c.server.getWorlds()) {
            var provider=world.getChunkManager().getLightingProvider();
            var work=LightingWork.of(provider);work.flush(provider);lighting|=work.pending(provider);
        }
        if(pending==null||lighting||!Readiness.complete(c))return;
        var packet=pending;pending=null;c.commands.reply(packet,c.commands.ok());
    }
}
