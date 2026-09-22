package mc.probe;

import mc.runtime.*;
import mc.contracts.*;
import com.google.gson.*;
import java.nio.file.*;
import java.util.*;
import net.fabricmc.api.ModInitializer;
import net.fabricmc.fabric.api.event.Event;
import net.fabricmc.fabric.api.event.lifecycle.v1.ServerTickEvents;
import net.minecraft.util.Identifier;

public final class PlayerProbe implements ModInitializer {
    int index,phase;boolean built,armed,done;
    JsonObject command;JsonArray expected;
    final List<Object> results=new ArrayList<>(),differences=new ArrayList<>();
    Path path;
    public void onInitialize() {
        if(!Boolean.getBoolean("mc.probe.player"))return;
        path=Path.of(System.getProperty("mc.probe.client.path"));
        var after=Identifier.of("mc_redstone_probe","player_after");
        ServerTickEvents.END_SERVER_TICK.addPhaseOrdering(Event.DEFAULT_PHASE,after);
        ServerTickEvents.END_SERVER_TICK.register(after,s->{try{tick();}catch(Exception e){
            Trace.write("player-result.json",Trace.gson.toJson(Map.of("error",e.toString())),false);throw new RuntimeException(e);}});
    }
    void tick() throws Exception {
        if(done||!RuntimeProbe.ready())return;var c=RuntimeMod.active;
        if(PlayerFixture.client(c)==null)return;
        if(!built){command=PlayerFixture.setup(c,index,phase);built=true;return;}
        if(phase==0) {
            if(!armed){PlayerFixture.write(path,command);armed=true;return;}
            var file=path.resolve("result.json");if(!Files.exists(file))return;
            var result=JsonParser.parseString(Files.readString(file)).getAsJsonObject();
            if(!result.get("id").equals(command.get("id")))return;
            expected=result.getAsJsonArray("rows");
            Trace.write("player-"+index+"-reference.json",result.toString(),false);
            phase=1;built=armed=false;return;
        }
        if(!armed) {
            armed=true;c.clock.accelerated=true;c.clock.step(WorldPacket.newBuilder().setOperation("Step")
                .setBodyJson("{\"args\":{}}").setIdentity(Identity.newBuilder().setRequestId(UUID.randomUUID().toString())).build(),PlayerFixture.ticks);return;
        }
        if(c.clock.tick==0)return;
        var state=PlayerMotionState.read((HumanPlayer)PlayerFixture.actor.entity);int n=(int)c.clock.tick;
        Trace.write("player-"+index+"-"+phase+".jsonl",state+"\n",n!=1);
        if(!expected.get(n-1).equals(state))differences.add(Events.fields("tick",n,"actor",state,"reference",expected.get(n-1)));
        if(n<PlayerFixture.ticks)return;
        results.add(Events.fields("case",PlayerFixture.kind,"role",phase,"differences",differences));differences.clear();
        built=armed=false;
        if(++phase==3){phase=0;index++;}
        if(index==PlayerFixture.cases.length){done=true;Trace.write("player-result.json",Trace.gson.toJson(results),false);}
    }
}
