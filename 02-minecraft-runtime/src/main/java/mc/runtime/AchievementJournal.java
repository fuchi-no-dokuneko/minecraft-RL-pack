package mc.runtime;

import com.google.gson.*;
import net.minecraft.advancement.AdvancementEntry;
import net.minecraft.server.network.ServerPlayerEntity;
import java.util.*;

public final class AchievementJournal {
    final Map<String,Long> criteria=new HashMap<>(),completed=new HashMap<>();
    final Map<String,String> rewardEvents=new HashMap<>();
    public static void granted(ServerPlayerEntity player,AdvancementEntry entry,String criterion) {
        var c=RuntimeMod.active;if(c==null)return;
        var a=c.actors.find(player);if(a==null)return;
        String id=entry.id().toString();var journal=a.achievements;
        journal.criteria.put(id+":"+criterion,c.clock.tick);
        c.events.emit("ADVANCEMENT_CRITERION",Events.fields("actor_uuid",a.id,"advancement_id",id,
            "criterion",criterion,"request_id",a.skills.requestId));
        if(player.getAdvancementTracker().getProgress(entry).isDone()&&!journal.completed.containsKey(id)) {
            journal.completed.put(id,c.clock.tick);
            var e=c.events.emit("ADVANCEMENT_COMPLETED",Events.fields("actor_uuid",a.id,"advancement_id",id,
                "life_index",a.life,"reward_experience",entry.value().rewards().experience(),
                "total_experience",player.totalExperience,"request_id",a.skills.requestId));
            journal.rewardEvents.put(id,e.get("event_id").getAsString());
        }
    }
    public static void trade(Core c,ActorState a) {
        if(!(a.entity instanceof HumanPlayer player))return;
        var entry=c.server.getAdvancementLoader().get(net.minecraft.util.Identifier.of("mc:soul_trade"));
        if(entry!=null)player.getAdvancementTracker().grantCriterion(entry,"trade");
    }
    public JsonObject read(ServerPlayerEntity p,AdvancementEntry entry) {
        String id=entry.id().toString();var progress=p.getAdvancementTracker().getProgress(entry);
        var parts=new JsonArray();
        for(String name:new TreeSet<>(entry.value().criteria().keySet())) {
            var part=progress.getCriterionProgress(name);
            parts.add(Events.fields("criterion",name,"obtained",part!=null&&part.isObtained(),
                "completed_tick",criteria.get(id+":"+name)));
        }
        return Events.fields("advancement_id",id,"done",progress.isDone(),"criteria",parts,
            "completed_tick",completed.get(id),"reward_event_id",rewardEvents.get(id));
    }
}
