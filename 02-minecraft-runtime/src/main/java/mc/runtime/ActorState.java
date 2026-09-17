package mc.runtime;

import com.google.gson.*;
import net.minecraft.entity.LivingEntity;

public final class ActorState {
    public final String id, species;
    public LivingEntity entity;
    public String session="", source="BUILTIN";
    public int life=1;
    public double dx,dz;
    public boolean jump,sprint,sneak;
    public SkillState skills=new SkillState();
    public AchievementJournal achievements=new AchievementJournal();
    public PatrolState patrol=new PatrolState();
    public ActorState(String id,String species,LivingEntity entity) {
        this.id=id;this.species=species;this.entity=entity;
    }
    public JsonObject json() {
        var j=new JsonObject(); j.addProperty("actor_uuid",id);j.addProperty("species",species);
        j.addProperty("entity_uuid",entity.getUuidAsString());j.addProperty("life_index",life);
        j.addProperty("entity_id",entity.getId());j.addProperty("eye_height",entity.getStandingEyeHeight());
        j.addProperty("entity_age",entity.age);
        j.addProperty("vehicle_uuid",entity.hasVehicle()?entity.getVehicle().getUuidAsString():null);
        j.add("limb_animation",ActorAnimation.read(entity));
        j.addProperty("life_state",entity.isAlive()?"ALIVE":"DEAD");
        j.addProperty("health",entity.getHealth());j.addProperty("controller",source);
        j.addProperty("max_health",entity.getMaxHealth());j.add("skills",skills.json());
        j.add("attributes",AttributeView.read(this));j.addProperty("burning",entity.isOnFire());
        if(entity instanceof net.minecraft.entity.mob.WitchEntity witch)j.add("self_ability",WitchSelf.view(witch));
        j.addProperty("actor_session_id",session);
        j.addProperty("yaw",entity.getYaw());j.addProperty("pitch",entity.getPitch());
        if(entity instanceof HumanPlayer player) {
            j.add("body",PlayerVitals.read(player));
            j.add("patrol",patrol.json(RuntimeMod.active));
            j.add("inventory",ItemData.inventory(RuntimeMod.active,player));
            j.add("player_screen",PlayerView.read(RuntimeMod.active,player));
            j.addProperty("attack_damage",player.getAttributeValue(net.minecraft.entity.attribute.EntityAttributes.GENERIC_ATTACK_DAMAGE));
            j.addProperty("armor",player.getAttributeValue(net.minecraft.entity.attribute.EntityAttributes.GENERIC_ARMOR));
            j.addProperty("simulation_updates",player.simulationUpdates);
            j.addProperty("food",player.getHungerManager().getFoodLevel());
            j.addProperty("saturation",player.getHungerManager().getSaturationLevel());
            j.addProperty("exhaustion",player.getHungerManager().getExhaustion());
        }
        var p=new JsonArray();p.add(entity.getX());p.add(entity.getY());p.add(entity.getZ());j.add("position",p);
        var v=new JsonArray();v.add(entity.getVelocity().x);v.add(entity.getVelocity().y);
        v.add(entity.getVelocity().z);j.add("velocity",v);
        return j;
    }
}
