package mc.runtime;

import com.google.gson.JsonObject;
import net.minecraft.entity.TntEntity;
import net.minecraft.util.math.Vec3d;

public final class TntShot extends TntEntity {
    final Core core;
    final String actorId;
    String requestId;
    JsonObject weapon,origin;
    Vec3d direction;
    double speed;
    double travelled;
    final java.util.Set<net.minecraft.util.math.ChunkPos> flightChunks=new java.util.HashSet<>();
    public TntShot(Core c,ActorState a) {
        this(c,a,a.entity.getWorld());
    }
    public TntShot(Core c,ActorState a,net.minecraft.world.World world) {
        super(world,a.entity.getX(),a.entity.getEyeY(),a.entity.getZ(),a.entity);
        core=c;actorId=a.id;requestId=a.skills.requestId;
        weapon=ItemData.encode(c,a.entity.getMainHandStack());
        origin=DamageSourceData.actor(c,a.entity,a.entity.getMainHandStack());origin.addProperty("request_id",requestId);
        direction=a.entity.getRotationVec(1).normalize();speed=c.rules.number("tnt_speed_blocks_per_tick");
        setVelocity(direction.multiply(speed));setNoGravity(true);setFuse(Integer.MAX_VALUE);
        addCommandTag("tnt_projectile");
    }
    @Override public void tick() {} // TickController advances each shot, including chunk transitions.
    @Override public void remove(RemovalReason reason) {TntChunks.release(this);super.remove(reason);}
    public void advance() {
        if(isRemoved())return;age++;
        var from=getPos();double length=Math.min(speed,100-travelled);var to=from.add(direction.multiply(length));
        TntChunks.load(this,from,to);
        var hit=TntCollision.first(this,from,to);
        if(hit!=null) {
            travelled+=from.distanceTo(hit.point());setPosition(hit.point());
            var event=json();event.addProperty("hit_kind",hit.kind());event.addProperty("target",hit.target());
            core.events.emit("TNT_HIT",event);TntExplosion.explode(this);removeShot("HIT");
        } else {travelled+=length;setPosition(to);if(travelled>=100)removeShot("RANGE");}
    }
    void removeShot(String reason) {var event=json();event.addProperty("reason",reason);core.events.emit("TNT_REMOVED",event);discard();}
    public JsonObject json() {
        var p=getPos();return Events.fields("entity_uuid",getUuidAsString(),"actor_uuid",actorId,"request_id",requestId,
            "position",new double[]{p.x,p.y,p.z},"travelled",travelled,"speed",speed,"weapon",weapon,
            "dimension_id",getWorld().getRegistryKey().getValue().toString());
    }
}
