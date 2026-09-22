package mc.probe;

import mc.runtime.*;
import net.minecraft.server.network.ServerPlayerEntity;
import net.minecraft.entity.attribute.EntityAttributes;
import java.util.*;

final class PlayerInventoryState {
    static com.google.gson.JsonObject read(Core c,ServerPlayerEntity p) {
        var slots=new ArrayList<Object>();
        for(int i=0;i<p.currentScreenHandler.slots.size();i++) {
            var stack=p.currentScreenHandler.getSlot(i).getStack();
            if(!stack.isEmpty())slots.add(Map.of("slot",i,"item",ItemData.encode(c,stack)));
        }
        var cursor=p.currentScreenHandler.getCursorStack();var a=p.getAbilities();
        return Events.fields("slots",slots,"cursor",cursor.isEmpty()?null:ItemData.encode(c,cursor),
            "health",p.getHealth(),"food",p.getHungerManager().getFoodLevel(),"saturation",p.getHungerManager().getSaturationLevel(),
            "max_health",p.getMaxHealth(),"armor",p.getArmor(),"attack",p.getAttributeValue(EntityAttributes.GENERIC_ATTACK_DAMAGE),
            "mode",p.interactionManager.getGameMode().asString(),"abilities",List.of(a.creativeMode,a.invulnerable,a.flying,a.allowFlying,a.allowModifyWorld),
            "experience",List.of(p.experienceLevel,p.experienceProgress,p.totalExperience));
    }
}
