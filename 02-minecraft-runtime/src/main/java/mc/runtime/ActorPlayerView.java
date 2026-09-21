package mc.runtime;

import com.google.gson.JsonObject;
import net.minecraft.entity.attribute.EntityAttributes;

public final class ActorPlayerView {
    public static void add(ActorState a,JsonObject j,HumanPlayer p) {
        var c=RuntimeMod.active;
        j.add("body",PlayerVitals.read(p));j.add("patrol",a.patrol.json(c));
        j.add("inventory",ItemData.inventory(c,p));j.add("player_screen",PlayerView.read(c,p));
        j.addProperty("attack_damage",p.getAttributeValue(EntityAttributes.GENERIC_ATTACK_DAMAGE));
        j.addProperty("armor",p.getAttributeValue(EntityAttributes.GENERIC_ARMOR));
        j.addProperty("simulation_updates",p.simulationUpdates);
        j.addProperty("food",p.getHungerManager().getFoodLevel());
        j.addProperty("saturation",p.getHungerManager().getSaturationLevel());
        j.addProperty("exhaustion",p.getHungerManager().getExhaustion());
    }
}
