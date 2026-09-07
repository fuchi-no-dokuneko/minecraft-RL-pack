package lab.minecraft.client;

import com.google.gson.JsonObject;
import lab.minecraft.*;
import net.fabricmc.fabric.api.client.networking.v1.ClientPlayNetworking;

public final class SyncState {
    public static JsonObject current;
    public static void init(){
        ClientPlayNetworking.registerGlobalReceiver(ActorSync.ID,(payload,context)->
            context.client().execute(()->{
                current=Json.parse(payload.json());
                if(context.client().world==null)return;
                for(var e:context.client().world.getEntities())if(e instanceof Actor a){
                    for(var entry:current.getAsJsonArray("actors")){
                        var data=entry.getAsJsonObject();
                        if(data.get("uuid").getAsString().equals(a.getUuidAsString())){
                            a.data=Json.GSON.fromJson(data,ActorData.class);
                            a.setPosition(data.get("x").getAsDouble(),data.get("y").getAsDouble(),data.get("z").getAsDouble());
                            a.prevX=a.lastRenderX=a.getX();a.prevY=a.lastRenderY=a.getY();a.prevZ=a.lastRenderZ=a.getZ();
                            a.setYaw(data.get("yaw").getAsFloat());a.prevYaw=a.getYaw();
                            a.setHeadYaw(a.getYaw());a.prevHeadYaw=a.getYaw();
                        }
                    }
                }
            }));
    }
}
