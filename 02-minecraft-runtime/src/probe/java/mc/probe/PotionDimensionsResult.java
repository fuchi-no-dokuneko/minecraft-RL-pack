package mc.probe;

import mc.runtime.*;
import com.google.gson.*;
import java.util.*;

final class PotionDimensionsResult {
    static final List<JsonObject> rows=new ArrayList<>();static JsonArray summon;
    static boolean record(Core c,String name) {
        var target=PotionDimensionsFixture.target;
        var shadow=PotionDimensionsFixture.shadow;var caster=PotionDimensionsFixture.caster;
        var events=new JsonArray();var hits=new JsonArray();var spawned=new JsonArray();
        long cursor=0;for(;;){var page=c.events.after(cursor);for(var e:page){
            var event=e.getAsJsonObject();events.add(event);cursor=event.get("event_seq").getAsLong();
            if(event.get("event_type").getAsString().equals("POTION_HIT"))hits.add(event);
            if(event.get("event_type").getAsString().equals("SPAWN")) {
                var p=event.getAsJsonObject("payload");spawned.add(Events.fields("species",p.get("species"),"position",p.get("position"),"dimension_id",p.get("dimension_id")));
            }
        }if(page.size()<100)break;}
        boolean pass=hits.size()==1;
        for(var e:events){var row=e.getAsJsonObject();if(!row.get("event_type").getAsString().equals("SPAWN_ATTEMPT"))continue;
            var p=row.getAsJsonObject("payload");pass&=p.get("dimension_id").getAsString().equals("minecraft:the_nether")&&p.get("region_id").getAsString().equals("unscoped");}
        if(pass){var p=hits.get(0).getAsJsonObject().getAsJsonObject("payload");
            pass=p.get("dimension_id").getAsString().equals("minecraft:the_nether")
                &&p.get("request_id").getAsString().equals(PotionDimensionsFixture.request);}
        pass&=switch(name) {
            case "COMMAND"->target.skills.commandTarget!=null&&shadow.skills.commandTarget==null;
            case "REVIVE"->target.life==2&&shadow.life==1&&!shadow.entity.isAlive()
                &&target.entity.getWorld()==PotionDimensionsFixture.nether&&!target.entity.getUuidAsString().equals(PotionDimensionsFixture.oldEntity);
            case "REVIVE_BLOCKED"->target.life==1&&!target.entity.isAlive()&&shadow.life==1;
            default->spawned.size()==3&&c.actors.all.values().stream().filter(a->a!=caster&&a!=target&&a!=shadow)
                .allMatch(a->a.entity.getWorld()==PotionDimensionsFixture.nether);
        };
        if(name.equals("SUMMON")){if(summon==null)summon=spawned;else pass&=summon.equals(spawned);}
        rows.add(Events.fields("case",name,"pass",pass,"world_uuid",c.worldId,"episode_id",c.episode,"tick",c.clock.tick,
            "events",events,"target_life",target.life,"shadow_life",shadow.life,"spawned",spawned));return pass;
    }
}
