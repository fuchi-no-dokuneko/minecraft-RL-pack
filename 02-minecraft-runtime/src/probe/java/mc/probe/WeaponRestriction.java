package mc.probe;

import mc.runtime.*;
import mc.content.Content;
import com.google.gson.*;
import net.minecraft.entity.EquipmentSlot;
import net.minecraft.item.ItemStack;

public final class WeaponRestriction {
    public static void check(Core c) {
        var actor=c.actors.all.values().stream().filter(a->a.species.equals("human_s")).findFirst().orElseThrow();
        var held=actor.entity.getMainHandStack().copy();int before=TntCannon.snapshot(c).size();
        String code="OK";
        try {
            actor.entity.equipStack(EquipmentSlot.MAINHAND,new ItemStack(Content.TNT_CANNON));
            var op=JsonParser.parseString("{\"action_type\":\"fire_tnt\",\"args\":{}}").getAsJsonObject();
            try {Operations.validate(c,actor,op);}
            catch(IllegalArgumentException error){code=error.getMessage();}
            int after=TntCannon.snapshot(c).size();
            boolean pass=code.equals("ACTOR_KIND_UNSUPPORTED")&&before==after;
            var result=Events.fields("status",pass?"PASS":"FAIL","world_uuid",c.worldId,
                "episode_id",c.episode,"tick",c.clock.tick,"actor_uuid",actor.id,"species",actor.species,
                "operation",op,"held_item","mc:tnt_cannon","code",code,"projectiles_before",before,"projectiles_after",after);
            Trace.write("system-weapon-restriction.json",result.toString(),false);
            if(!pass)throw new AssertionError(result);
        } finally {actor.entity.equipStack(EquipmentSlot.MAINHAND,held);}
    }
}
