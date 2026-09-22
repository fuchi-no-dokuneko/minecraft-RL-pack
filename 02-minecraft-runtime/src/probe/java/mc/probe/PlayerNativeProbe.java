package mc.probe;

import mc.runtime.*;
import com.google.gson.*;
import net.fabricmc.api.ModInitializer;
import net.fabricmc.fabric.api.event.lifecycle.v1.ServerTickEvents;
import java.util.*;

public final class PlayerNativeProbe implements ModInitializer {
    boolean done;
    public void onInitialize() {
        if(!Boolean.getBoolean("mc.probe.player_native"))return;
        ServerTickEvents.END_SERVER_TICK.register(s->{
            if(done||!RuntimeProbe.ready())return;done=true;var c=RuntimeMod.active;
            var rows=new ArrayList<Object>();String status="PASS",error="";
                for(String kind:List.of("place","break","lever","armor_damage","status_effect","boat","sleep","dimension","respawn","enchant","trade","fishing","brewing")) {
                    try {
                    HungerFixture.reset(c,4);var states=new LinkedHashMap<String,JsonObject>();
                    for(var p:HungerFixture.players) {
                        var a=c.actors.find(p);String role=a==null?"vanilla":a.species;
                        var extra=List.of("place","break","lever").contains(kind)?PlayerBlockCases.run(p,kind):
                            List.of("enchant","trade").contains(kind)?PlayerCommerceCases.run(p,kind):
                            kind.equals("fishing")?PlayerUtilityCases.fish(p):kind.equals("brewing")?PlayerBrewingCase.run(p):PlayerWorldCases.run(p,kind);
                        if(kind.equals("respawn"))p=a==null?HungerFixture.reference:(HumanPlayer)a.entity;
                        var state=PlayerInventoryState.read(c,p);state.add("extra",extra);states.put(role,state);
                    }
                    rows.add(Events.fields("case",kind,"world_uuid",c.worldId,"episode_id",c.episode,"tick",c.clock.tick,"states",states));
                    if(!states.get("vanilla").equals(states.get("human_r"))||!states.get("vanilla").equals(states.get("human_s")))
                        throw new IllegalStateException("NATIVE_PLAYER_DIFFERENCE "+kind);
                    }catch(Exception e){status="FAIL";error+=kind+": "+e+"; ";rows.add(Events.fields("case",kind,"error",e.toString()));}
                }
            Trace.write("player_native-result.json",Trace.gson.toJson(Map.of("status",status,"error",error,"rows",rows)),false);
        });
    }
}
