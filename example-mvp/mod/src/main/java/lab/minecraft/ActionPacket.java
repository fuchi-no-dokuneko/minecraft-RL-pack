package lab.minecraft;

import com.google.gson.JsonObject;
import lab.minecraft.rpc.Wire;

public final class ActionPacket {
    public static Wire.ActorAction.Builder read(JsonObject q){
        return Wire.ActorAction.newBuilder().setKind(Json.str(q,"kind",""))
            .setDx(number(q,"dx")).setDz(number(q,"dz")).setYaw(number(q,"yaw"))
            .setTargetId(Json.str(q,"target_id",""))
            .setAbility(Json.str(q,"ability",""))
            .setSlot(Json.num(q,"slot",0)).setTargetSlot(Json.num(q,"target_slot",0))
            .setEquipmentSlot(Json.str(q,"equipment_slot",""));
    }
    private static double number(JsonObject q,String key){return q.has(key)?q.get(key).getAsDouble():0;}
}
