package mc.runtime;

import com.google.gson.*;
import net.minecraft.entity.attribute.EntityAttributes;
import net.minecraft.util.math.*;
import java.util.*;

public final class BirthService {
    public static JsonObject prepare(Core c,ActorState actor,JsonObject args,Random random,Set<BlockPos> reserved) {
        var station=EconomyStations.check(c,actor,args,true);int cost=c.rules.integer("birth_soul_cost");
        if(actor.skills.souls<cost)throw new IllegalArgumentException("INSUFFICIENT_RESOURCE");
        var position=Locations.nearby(c,station.toBottomCenterPos(),1.5).stream()
            .filter(p->!reserved.contains(BlockPos.ofFloored(p))).findFirst().orElseThrow(()->new IllegalArgumentException("BLOCKED_POSITION"));
        reserved.add(BlockPos.ofFloored(position));
        var attributes=new JsonObject();
        for(String key:List.of("max_health","attack_damage","armor"))
            attributes.add(key,Weighted.draw(c.rules.data.getAsJsonObject("birth_attribute_pools").getAsJsonArray(key),random));
        return Events.fields("actor_uuid",new UUID(random.nextLong(),random.nextLong()).toString(),
            "species",c.rules.data.get("birth_actor_kind"),"position",new double[]{position.x,position.y,position.z},
            "cost",cost,"attributes",attributes);
    }
    public static JsonObject execute(Core c,ActorState actor,JsonObject plan) {
        var pos=plan.getAsJsonArray("position");
        var child=ActorFactory.create(c,plan.get("actor_uuid").getAsString(),plan.get("species").getAsString(),pos.get(0).getAsDouble(),pos.get(2).getAsDouble());
        var attributes=plan.getAsJsonObject("attributes");
        child.entity.getAttributeInstance(EntityAttributes.GENERIC_MAX_HEALTH).setBaseValue(attributes.get("max_health").getAsDouble());
        child.entity.getAttributeInstance(EntityAttributes.GENERIC_ATTACK_DAMAGE).setBaseValue(attributes.get("attack_damage").getAsDouble());
        child.entity.getAttributeInstance(EntityAttributes.GENERIC_ARMOR).setBaseValue(attributes.get("armor").getAsDouble());
        child.entity.setHealth(child.entity.getMaxHealth());c.actors.all.put(child.id,child);
        int cost=plan.get("cost").getAsInt();actor.skills.souls-=cost;
        return Events.fields("resource_delta",-cost,"actor_delta",child.json(),"item_delta",new JsonArray(),
            "initial_advancements",PlayerProgress.read((HumanPlayer)child.entity));
    }
}
