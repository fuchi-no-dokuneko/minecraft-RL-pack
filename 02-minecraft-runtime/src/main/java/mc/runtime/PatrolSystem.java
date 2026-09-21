package mc.runtime;

public final class PatrolSystem {
    public static void tick(Core c) {
        for(var a:c.actors.all.values())if(a.species.equals("human_s")&&a.entity.isAlive()) {
            a.dx=0;a.dz=0;a.jump=false;a.sprint=false;a.sneak=false;
            tick(c,a);c.actors.input(a);
        }
    }
    static void tick(Core c,ActorState a) {
        var s=a.patrol;s.target=PatrolTargets.select(a);
        if(s.target!=null){s.mode(c,a,"COMBAT");PatrolCombat.tick(c,a);return;}
        PatrolRanged.cancel(a);
        if(s.mode.equals("COMBAT"))s.mode(c,a,"RETURN");
        if(s.waypoints.isEmpty())return;
        if(s.mode.equals("DWELL")) {
            if(c.clock.tick<s.until)return;
            if(s.index+1>=s.waypoints.size()&&!s.loop){s.pathStatus="COMPLETE";return;}
            s.index=(s.index+1)%s.waypoints.size();s.mode(c,a,"PATROL");
        }
        var goal=s.waypoints.get(s.index);
        if(PlayerPath.near(a.entity.getPos(),goal,.35)) {
            s.until=c.clock.tick+s.dwell;s.mode(c,a,"DWELL");s.pathStatus="ARRIVED";
            c.events.emit("PATROL_ARRIVED",Events.fields("actor_uuid",a.id,"waypoint_index",s.index,"dwell_until",s.until));
            return;
        }
        move(c,a,goal);
    }
    public static void move(Core c,ActorState a,net.minecraft.util.math.Vec3d goal) {
        var s=a.patrol;if(s.path==null)s.path=new PlayerPath((HumanPlayer)a.entity);
        boolean ok=s.path.move(c,a,goal);String status=ok?"MOVING":"PATH_BLOCKED";
        if(!ok&&!s.pathStatus.equals(status))c.events.emit("PATROL_BLOCKED",Events.fields("actor_uuid",a.id,"waypoint_index",s.index));
        s.pathStatus=status;
    }
}
