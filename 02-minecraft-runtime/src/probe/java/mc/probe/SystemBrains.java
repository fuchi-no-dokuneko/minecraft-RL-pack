package mc.probe;

import mc.runtime.*;
import mc.probe.mixin.*;
import net.minecraft.entity.mob.MobEntity;
import com.google.gson.*;
import java.util.*;

public final class SystemBrains {
    public static JsonArray read(Core c) {
        var rows=new JsonArray();
        c.actors.all.values().stream().sorted(Comparator.comparing(a->a.id)).forEach(a->{
            if(!(a.entity instanceof MobEntity m))return;
            var n=m.getNavigation();var p=n.getCurrentPath();var control=m.getMoveControl();
            var nodes=new ArrayList<Object>();
            if(p!=null)for(int i=0;i<p.getLength();i++){var b=p.getNodePos(i);nodes.add(List.of(b.getX(),b.getY(),b.getZ()));}
            var fields=(NavigationProbe)n;var goals=(GoalsProbe)m;
            var target=c.actors.find(m.getTarget());
            rows.add(Events.fields("actor_uuid",a.id,"target",target==null?"":target.id,
                "yaw",m.getYaw(),"head_yaw",m.headYaw,"body_yaw",m.bodyYaw,"age",m.age,
                "follow_range",m.getAttributeValue(net.minecraft.entity.attribute.EntityAttributes.GENERIC_FOLLOW_RANGE),"left_handed",m.isLeftHanded(),
                "forward",m.forwardSpeed,"sideways",m.sidewaysSpeed,"speed",m.getMovementSpeed(),
                "moving",control.isMoving(),"move_target",List.of(control.getTargetX(),control.getTargetY(),control.getTargetZ()),
                "nodes",nodes,"node_index",p==null?-1:p.getCurrentNodeIndex(),
                "nav_tick",fields.ticks(),"path_start",fields.started(),"waited",fields.waited(),"timeout",fields.timeout(),
                "active_age",fields.active()==0?0:c.server.getOverworld().getTime()-fields.active(),
                "recalculated_age",fields.recalculated()==0?0:c.server.getOverworld().getTime()-fields.recalculated(),
                "goals",running(goals.goals()),"target_goals",running(goals.targets())));
        });return rows;
    }
    static List<String> running(net.minecraft.entity.ai.goal.GoalSelector goals) {
        return goals.getGoals().stream().filter(g->g.isRunning()).map(g->g.getPriority()+":"+g.getGoal().getClass().getSimpleName()).toList();
    }
}
