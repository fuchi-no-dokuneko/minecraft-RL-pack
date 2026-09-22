package mc.probe;

import mc.runtime.*;
import com.google.gson.*;
import net.fabricmc.api.ModInitializer;
import net.fabricmc.fabric.api.event.lifecycle.v1.ServerTickEvents;
import net.minecraft.server.network.ServerPlayerEntity;
import java.util.*;
import java.util.function.Consumer;

public final class PlayerItemsProbe implements ModInitializer {
    boolean done;Core c;final List<Object> rows=new ArrayList<>();
    public void onInitialize() {
        if(!Boolean.getBoolean("mc.probe.player_items"))return;
        ServerTickEvents.END_SERVER_TICK.register(s->{
            if(done||!RuntimeProbe.ready())return;done=true;c=RuntimeMod.active;
            try {
                HungerFixture.reset(c,4);PlayerItemCases.run(this);
                Trace.write("player_items-result.json",Trace.gson.toJson(Map.of("status","PASS","rows",rows)),false);
            }catch(Exception e) {
                Trace.write("player_items-result.json",Trace.gson.toJson(Map.of("status","FAIL","error",e.toString(),"rows",rows)),false);
            }
        });
    }
    void check(String name,Consumer<ServerPlayerEntity> operation) {
        var values=new LinkedHashMap<String,JsonObject>();
        for(var p:HungerFixture.players) {
            operation.accept(p);
            var a=c.actors.find(p);values.put(a==null?"vanilla":a.species,PlayerInventoryState.read(c,p));
        }
        rows.add(Events.fields("case",name,"tick",c.clock.tick,"world_uuid",c.worldId,"episode_id",c.episode,"states",values));
        if(!values.get("vanilla").equals(values.get("human_r"))||!values.get("vanilla").equals(values.get("human_s")))
            throw new IllegalStateException("PLAYER_ITEM_DIFFERENCE "+name);
        if(name.equals("crafting_inputs"))for(var p:HungerFixture.players)
            if(!p.currentScreenHandler.getSlot(0).getStack().isOf(net.minecraft.item.Items.CRAFTING_TABLE))throw new IllegalStateException("NO_RECIPE");
        if(name.equals("equipment_damage"))for(var p:HungerFixture.players)
            if(p.getEquippedStack(net.minecraft.entity.EquipmentSlot.CHEST).getDamage()!=7)throw new IllegalStateException("ARMOR_COMPONENT_LOST");
    }
}
