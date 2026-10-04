package mc.runtime;

import com.google.gson.*;
import java.util.*;
import net.minecraft.entity.attribute.EntityAttributes;
import net.minecraft.world.GameMode;

public final class HumanTemplate {
    public static void check(JsonObject j) {
        if(!Set.of("survival","adventure").contains(j.get("game_mode").getAsString()))WorldSettings.bad();
        String[] keys={"max_health","attack_damage","armor","saturation"};double[] max={1024,2048,30,20};
        for(int i=0;i<keys.length;i++) {
            double v=j.get(keys[i]).getAsDouble();
            if(!Double.isFinite(v)||v<0||v>max[i]||i==0&&v==0)WorldSettings.bad();
        }
        SpawnRules.integer(j.get("food"),0,20);
        if(j.get("saturation").getAsDouble()>j.get("food").getAsInt())WorldSettings.bad();
        var slots=new HashSet<Integer>();
        for(var value:j.getAsJsonArray("inventory")) {
            var row=value.getAsJsonObject();SpawnRules.integer(row.get("slot"),0,40);
            if(!slots.add(row.get("slot").getAsInt()))WorldSettings.bad();
        }
    }
    public static void validate(Core c,Rules rules) {
        for(var row:rules.data.getAsJsonObject("human_template").getAsJsonArray("inventory"))
            ItemData.decode(c,row.getAsJsonObject().getAsJsonObject("stack"));
    }
    public static void apply(Core c,HumanPlayer p) {
        var j=c.rules.data.getAsJsonObject("human_template");
        p.changeGameMode(GameMode.byName(j.get("game_mode").getAsString()));
        p.getAttributeInstance(EntityAttributes.GENERIC_MAX_HEALTH).setBaseValue(j.get("max_health").getAsDouble());
        p.getAttributeInstance(EntityAttributes.GENERIC_ATTACK_DAMAGE).setBaseValue(j.get("attack_damage").getAsDouble());
        p.getAttributeInstance(EntityAttributes.GENERIC_ARMOR).setBaseValue(j.get("armor").getAsDouble());
        p.setHealth(p.getMaxHealth());p.getHungerManager().setFoodLevel(j.get("food").getAsInt());
        p.getHungerManager().setSaturationLevel(j.get("saturation").getAsFloat());p.getHungerManager().setExhaustion(0);
        p.getInventory().clear();
        for(var value:j.getAsJsonArray("inventory")) {
            var row=value.getAsJsonObject();p.getInventory().setStack(row.get("slot").getAsInt(),ItemData.decode(c,row.getAsJsonObject("stack")));
        }
    }
}
