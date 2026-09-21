package mc.probe;

import mc.runtime.*;
import net.minecraft.entity.*;
import net.minecraft.server.world.ServerWorld;
import net.minecraft.scoreboard.Team;
import com.google.gson.JsonParser;

public final class PatrolCases {
    static final String[] names={"skeleton_r","zombie_r","witch_r","creeper_r","diagonal",
        "vertical","invisible","allied","retained_far","revenge_player","revenge_creeper","animal"};
    static ActorState guard;static LivingEntity candidate;static PatrolReference reference;static Team team;
    static void setup(Core c,String name) {
        Reset.apply(c,JsonParser.parseString("{\"scene\":\"gameplay\",\"actors\":[{\"key\":\"guard\",\"species\":\"human_s\",\"x\":-4.5,\"z\":-12.5}]}").getAsJsonObject());
        guard=c.actors.all.values().iterator().next();var p=guard.entity;var w=p.getWorld();
        String kind=name.endsWith("_r")?name:name.equals("revenge_player")?"human_r":name.equals("revenge_creeper")?"creeper_r":"zombie_r";
        if(name.equals("animal")){candidate=EntityType.PIG.create(w);w.spawnEntity(candidate);}
        else {var id=new java.util.UUID(0,java.util.Arrays.asList(names).indexOf(name)+1).toString();
            var a=ActorFactory.create(c,id,kind,0,-12.5);c.actors.all.put(a.id,a);candidate=a.entity;}
        double dx=name.equals("diagonal")?12:4;
        candidate.refreshPositionAndAngles(p.getX()+dx,64+(name.equals("vertical")?7:0),p.getZ()+(name.equals("diagonal")?12:0),0,0);
        candidate.setInvisible(name.equals("invisible"));
        reference=new PatrolReference((ServerWorld)w);reference.refreshPositionAndAngles(p.getX(),p.getY(),p.getZ(),0,0);
        if(name.equals("allied")) {
            var board=c.server.getScoreboard();team=board.addTeam("patrol_probe");
            for(var e:new Entity[]{p,reference,candidate})board.addScoreHolderToTeam(e.getNameForScoreboard(),team);
        }
        if(name.startsWith("revenge")){p.age=10;reference.age=10;p.setAttacker(candidate);reference.setAttacker(candidate);}
    }
    static void clear(Core c) {
        if(candidate!=null&&c.actors.find(candidate)==null)candidate.discard();
        if(team!=null){c.server.getScoreboard().removeTeam(team);team=null;}
    }
}
