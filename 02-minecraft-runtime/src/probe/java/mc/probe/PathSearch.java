package mc.probe;

import mc.runtime.*;
import com.google.gson.*;
import net.minecraft.entity.mob.MobEntity;
import net.minecraft.entity.ai.pathing.*;
import net.minecraft.util.math.BlockPos;
import java.util.*;

public final class PathSearch {
    static String file;static JsonObject row;static JsonArray expansions;
    public static void open(int cycle){file="path-search-"+cycle+".jsonl";Trace.write(file,"",false);}
    public static void begin(MobEntity mob,Set<BlockPos> targets,float range,int distance,float multiplier) {
        row=null;var c=RuntimeMod.active;
        if(file==null||c==null||c.clock.tick<90||c.clock.tick>101)return;
        var a=c.actors.find(mob);if(a==null)return;
        row=Events.fields("tick",c.clock.tick,"actor_uuid",a.id,"position",vec(mob.getPos()),
            "range",range,"distance",distance,"multiplier",multiplier,
            "targets",targets.stream().map(p->List.of(p.getX(),p.getY(),p.getZ())).toList());
        expansions=new JsonArray();row.add("expansions",expansions);
    }
    public static Object node(PathNode n) {
        return Map.of("xyz",List.of(n.x,n.y,n.z),"type",n.type.name(),"penalty",n.penalty,
            "length",n.pathLength,"cost",n.penalizedPathLength,"weight",n.heapWeight,"visited",n.visited);
    }
    public static void expand(PathNode from,PathNode[] nodes,int count) {
        if(row==null)return;var out=new ArrayList<>();
        for(int i=0;i<count;i++)out.add(node(nodes[i]));
        expansions.add(Events.fields("from",node(from),"next",out));
    }
    public static void end(Path path) {
        if(row==null)return;var out=new ArrayList<>();
        if(path!=null)for(int i=0;i<path.getLength();i++)out.add(node(path.getNode(i)));
        row.add("result",Trace.gson.toJsonTree(out));
        row.addProperty("reaches_target",path!=null&&path.reachesTarget());
        Trace.write(file,row+"\n",true);row=null;
    }
    static List<Double> vec(net.minecraft.util.math.Vec3d p){return List.of(p.x,p.y,p.z);}
}
