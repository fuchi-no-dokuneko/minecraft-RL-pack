package mc.probe;

import mc.runtime.*;
import com.google.gson.*;
import net.minecraft.entity.EntityType;
import net.minecraft.entity.mob.WitchEntity;
import net.minecraft.entity.projectile.thrown.PotionEntity;
import java.util.*;

final class PotionSwitchFixture {
    static ActorState actor;
    static WitchEntity reference;
    static JsonObject inventory;
    static void setup(Core c) {
        Reset.apply(c,JsonParser.parseString("{\"scene\":\"gameplay\",\"actors\":[{\"key\":\"w\",\"species\":\"witch_r\",\"x\":-0.5,\"z\":-13},{\"key\":\"h\",\"species\":\"human_r\",\"x\":0,\"z\":-9}]}").getAsJsonObject());
        actor=c.actors.all.values().stream().filter(a->a.species.equals("witch_r")).findFirst().orElseThrow();
        var target=c.actors.all.values().stream().filter(a->a.species.equals("human_r")).findFirst().orElseThrow();
        inventory=actor.skills.json().getAsJsonObject("potions").deepCopy();
        FeatureCommands.apply(c,"SetFeature",Events.fields("feature_id","training_potions","enabled",false));
        reference=new WitchEntity(EntityType.WITCH,c.server.getOverworld());
        reference.refreshPositionAndAngles(.5,64,-13,0,0);c.server.getOverworld().spawnEntity(reference);
        reference.shootAt(target.entity,1);((WitchEntity)actor.entity).shootAt(target.entity,1);
    }
    static JsonObject result(Core c) {
        var rows=new LinkedHashMap<String,JsonObject>();
        for(var e:c.server.getOverworld().iterateEntities())if(e instanceof PotionEntity p) {
            String key=p.getOwner()==actor.entity?"actor":p.getOwner()==reference?"reference":null;
            if(key!=null)rows.put(key,Events.fields("class",p.getClass().getName(),"item",ItemData.encode(c,p.getStack())));
        }
        if(rows.size()!=2)return null;
        boolean equal=rows.get("actor").equals(rows.get("reference"));
        boolean stock=inventory.equals(actor.skills.json().getAsJsonObject("potions"));
        return Events.fields("status",equal&&stock?"PASS":"FAIL","tick",c.clock.tick,
            "projectiles",rows,"inventory_before",inventory,"inventory_after",actor.skills.json().get("potions"),
            "features",Capabilities.read(c).get("features"));
    }
}
