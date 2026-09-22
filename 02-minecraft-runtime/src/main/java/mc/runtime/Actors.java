package mc.runtime;

import com.google.gson.*;
import net.minecraft.entity.EntityType;
import net.minecraft.entity.mob.WitchEntity;
import java.util.*;

public final class Actors {
    final Core core;
    public final Map<String, ActorState> all = new LinkedHashMap<>();
    public Actors(Core core) { this.core=core; }
    public void reset() {
        ActorSetup.reset(core,all);
    }
    public ActorState require(String id) {
        var actor=all.get(id);
        if(actor==null) throw new IllegalArgumentException("ACTOR_UNKNOWN");
        return actor;
    }
    public ActorState find(net.minecraft.entity.Entity entity) {
        if(entity==null)return null;return all.values().stream().filter(a->a.entity==entity).findFirst().orElse(null);
    }
    public void clearInputs() {
        all.values().stream().filter(a->a.source.startsWith("EXTERNAL")).forEach(Actors::clear);
    }
    public static void clear(ActorState a) {
        a.dx=0;a.dz=0;a.jump=false;a.sprint=false;a.sneak=false;a.skills.operation=null;
        a.entity.forwardSpeed=0;a.entity.sidewaysSpeed=0;a.entity.setJumping(false);
        if(a.source.equals("EXTERNAL_ACTIVE"))a.source="EXTERNAL_WAIT";
    }
    public void inputs() {
        for(var a:all.values()) if(a.source.startsWith("EXTERNAL"))input(a);
    }
    public void input(ActorState a) {
            float playerScale=1;
            if(a.entity instanceof HumanPlayer p) {
                if(p.isInSneakingPose()||p.isCrawling())
                    playerScale=(float)p.getAttributeValue(net.minecraft.entity.attribute.EntityAttributes.PLAYER_SNEAKING_SPEED);
                if(p.isUsingItem()&&!p.hasVehicle())playerScale*=.2f;
                p.setJumping(a.jump);p.setSneaking(a.sneak);
                p.setSprinting(a.sprint&&!a.sneak&&p.getHungerManager().getFoodLevel()>6);
            }
            double yaw=Math.toRadians(a.entity.getYaw());
            float speed=(float)a.entity.getAttributeValue(net.minecraft.entity.attribute.EntityAttributes.GENERIC_MOVEMENT_SPEED);
            a.entity.setMovementSpeed(speed);
            // Vanilla MobEntity.setMovementSpeed also scales its forward input.
            double scale=a.entity instanceof net.minecraft.entity.mob.MobEntity?speed:playerScale;
            a.entity.forwardSpeed=(float)((-Math.sin(yaw)*a.dx+Math.cos(yaw)*a.dz)*scale);
            a.entity.sidewaysSpeed=(float)((Math.cos(yaw)*a.dx+Math.sin(yaw)*a.dz)*scale);
    }
    public void simulateHumans() {
        all.values().forEach(a->{if(a.entity instanceof HumanPlayer p)p.simulate();});
    }
    public JsonArray snapshot() {
        var array=new JsonArray();all.values().forEach(a->array.add(a.json()));return array;
    }
}
