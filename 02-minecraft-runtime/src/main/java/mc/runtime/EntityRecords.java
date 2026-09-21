package mc.runtime;

import com.google.gson.*;
import net.minecraft.nbt.NbtCompound;
import net.minecraft.entity.*;
import net.minecraft.registry.Registries;

public final class EntityRecords {
    public static void add(Core c,Region region,JsonArray rows) {
        Dimensions.world(c,region.dimension()).iterateEntities().forEach(e->{
            if(e.isRemoved()||!region.contains(e.getX(),e.getY(),e.getZ()))return;
            var nbt=new NbtCompound();e.writeNbt(nbt);
            var row=Events.fields("kind","entity","entity_uuid",e.getUuidAsString(),
                "entity_type",Registries.ENTITY_TYPE.getId(e.getType()).toString(),"entity_age",e.age,
                "position",new double[]{e.getX(),e.getY(),e.getZ()},"nbt",NbtJson.encode(nbt));
            var actor=c.actors.find(e);if(actor!=null)row.add("actor",actor.json());
            if(e instanceof LivingEntity living) {
                var equipment=new JsonObject();
                for(var slot:EquipmentSlot.values()) {
                    var item=living.getEquippedStack(slot);
                    if(!item.isEmpty())equipment.add(slot.getName(),ItemData.encode(c,item));
                }
                row.add("equipment",equipment);
            }
            if(e instanceof ItemEntity item)row.add("item",ItemData.encode(c,item.getStack()));
            if(e instanceof SoulOrb soul) {
                row.addProperty("soul_count",soul.count);var target=c.souls.target(soul);
                row.add("attraction",Events.fields("eligible",target!=null,"radius",10,
                    "target_actor_uuid",target==null?null:target.id,
                    "distance",target==null?null:target.entity.getPos().distanceTo(soul.getPos())));
            }
            if(e instanceof TntShot shot)row.add("projectile",shot.json());
            if(e instanceof TrainingPotion potion)row.add("training_potion",Events.fields("actor_uuid",potion.actor.id,
                "potion_kind",potion.kind,"request_id",potion.requestId));
            rows.add(row);
        });
    }
}
