package mc.probe;

import mc.runtime.*;
import net.fabricmc.api.ModInitializer;
import net.fabricmc.fabric.api.event.lifecycle.v1.ServerTickEvents;

public final class PotionSwitchProbe implements ModInitializer {
    int stage,waited;
    public void onInitialize() {
        if(!Boolean.getBoolean("mc.probe.potion_switch"))return;
        ServerTickEvents.END_SERVER_TICK.register(s->{
            if(stage==2||!RuntimeProbe.ready())return;var c=RuntimeMod.active;
            try {
                if(stage==0){PotionSwitchFixture.setup(c);stage=1;return;}
                var result=PotionSwitchFixture.result(c);
                if(result==null) {
                    if(++waited<40)return;
                    throw new IllegalStateException("VANILLA_PROJECTILES_MISSING");
                }
                stage=2;Trace.write("potion_switch-result.json",result.toString(),false);
            }catch(Throwable error) {
                stage=2;Trace.write("potion_switch-result.json",Events.fields("status","FAIL","error",error.toString()).toString(),false);
            }
        });
    }
}
