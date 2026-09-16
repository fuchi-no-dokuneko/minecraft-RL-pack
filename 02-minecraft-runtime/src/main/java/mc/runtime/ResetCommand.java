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
        var provider=c.server.getOverworld().getChunkManager().getLightingProvider();
        var work=LightingWork.of(provider);work.flush(provider);
        if(pending==null||work.pending(provider))return;
        var packet=pending;pending=null;c.commands.reply(packet,c.commands.ok());
    }
}
