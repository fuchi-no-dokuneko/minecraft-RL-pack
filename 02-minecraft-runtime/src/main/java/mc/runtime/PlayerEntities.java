package mc.runtime;

import com.google.gson.JsonObject;
import net.minecraft.entity.Entity;
import net.minecraft.util.Hand;
import net.minecraft.util.math.Vec3d;
import java.util.UUID;

public final class PlayerEntities {
    static Entity target(HumanPlayer p,JsonObject args) {
        UUID id;
        try{id=UUID.fromString(args.get("entity_uuid").getAsString());}
        catch(RuntimeException e){throw new IllegalArgumentException("CONFIG_INVALID");}
        var entity=p.getServerWorld().getEntity(id);
        if(entity==null||entity.isRemoved())throw new IllegalArgumentException("ENTITY_UNKNOWN");
        if(entity==p)throw new IllegalArgumentException("ACTION_UNSUPPORTED");
        if(!p.canInteractWithEntity(entity,0)||!p.canSee(entity))throw new IllegalArgumentException("OUT_OF_RANGE");
        return entity;
    }
    static Vec3d hit(Entity e,JsonObject args) {
        if(!args.has("hit"))return e.getBoundingBox().getCenter().subtract(e.getPos());
        var j=args.getAsJsonObject("hit");double x=j.get("x").getAsDouble(),y=j.get("y").getAsDouble(),z=j.get("z").getAsDouble();
        var v=new Vec3d(x,y,z);
        if(!Double.isFinite(x)||!Double.isFinite(y)||!Double.isFinite(z)||!e.getBoundingBox().expand(e.getTargetingMargin()+.001).contains(e.getPos().add(v)))
            throw new IllegalArgumentException("CONFIG_INVALID");
        return v;
    }
    public static void validate(HumanPlayer p,JsonObject args) {
        String op=args.get("operation_id").getAsString();
        if(op.equals("dismount")){if(!p.hasVehicle())throw new IllegalArgumentException("ACTION_UNSUPPORTED");return;}
        var entity=target(p,args);
        if(op.equals("interact_entity"))hit(entity,args);
        else if(p.getAttackCooldownProgress(.5f)<1)throw new IllegalArgumentException("COOLDOWN");
    }
    public static String run(HumanPlayer p,JsonObject args) {
        String op=args.get("operation_id").getAsString();
        if(op.equals("dismount")){p.stopRiding();return "SUCCESS";}
        var entity=target(p,args);
        if(op.equals("attack_entity")){p.attack(entity);return "SUCCESS";}
        var hand=PlayerHand.read(args);
        var result=entity.interactAt(p,hit(entity,args),hand);
        return (result.isAccepted()?result:p.interact(entity,hand)).toString();
    }
}
