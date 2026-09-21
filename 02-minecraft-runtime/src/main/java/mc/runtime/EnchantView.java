package mc.runtime;

import com.google.gson.*;
import net.minecraft.registry.RegistryKeys;
import net.minecraft.screen.EnchantmentScreenHandler;

public final class EnchantView {
    public static JsonObject read(HumanPlayer p) {
        if(!(p.currentScreenHandler instanceof EnchantmentScreenHandler h))return null;
        var registry=p.getWorld().getRegistryManager().get(RegistryKeys.ENCHANTMENT);
        var rows=new JsonArray();
        for(int i=0;i<3;i++) {
            String id=h.enchantmentId[i]<0?null:registry.getEntry(h.enchantmentId[i])
                .map(e->e.registryKey().getValue().toString()).orElse(null);
            String reason=EnchantButtons.reason(p,h,i);
            rows.add(Events.fields("button",i,"required_level",h.enchantmentPower[i],"level_cost",i+1,
                "lapis_cost",i+1,"enchantment_id",id,"enchantment_level",h.enchantmentLevel[i],
                "available",reason.equals("OK"),"reason",reason));
        }
        return Events.fields("seed",h.getSeed(),"player_level",p.experienceLevel,
            "lapis_count",h.getLapisCount(),"options",rows);
    }
}
