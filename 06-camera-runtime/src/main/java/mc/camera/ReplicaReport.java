package mc.camera;

import com.google.gson.JsonObject;
import net.minecraft.client.MinecraftClient;

public final class ReplicaReport {
    public static void attach(MinecraftClient c,JsonObject output,JsonObject view) {
        output.addProperty("particle_count",c.particleManager.getDebugString());
        output.add("human_appearance",HumanAppearance.read(c,view));
        output.add("vehicles_applied",VehicleReplica.read(c,view));
        output.add("fishing_applied",FishingReplica.read(c,view));
        output.add("souls_applied",SoulReplica.read(c,view));
        output.add("tnt_applied",TntReplica.read(c,view));
        output.add("equipment_applied",EquipmentReplicaSet.read(c,view));
    }
}
