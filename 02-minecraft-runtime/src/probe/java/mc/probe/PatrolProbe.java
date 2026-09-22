package mc.probe;

import mc.runtime.*;
import net.fabricmc.api.ModInitializer;
import net.fabricmc.fabric.api.event.lifecycle.v1.ServerTickEvents;
import java.util.*;

public final class PatrolProbe implements ModInitializer {
    boolean done;
    public void onInitialize() {
        if(!Boolean.getBoolean("mc.probe.patrol"))return;
        ServerTickEvents.END_SERVER_TICK.register(s->{
            if(done||!RuntimeProbe.ready())return;done=true;
            var c=RuntimeMod.active;var rows=new ArrayList<Object>();boolean pass=true;
            try {
                for(String name:PatrolCases.names) {
                    PatrolCases.setup(c,name);var g=PatrolCases.guard;var r=PatrolCases.reference;
                    if(name.equals("retained_far")) {
                        for(int i=0;i<100;i++){g.patrol.target=PatrolTargets.select(g);r.select();}
                        if(r.getTarget()!=PatrolCases.candidate)throw new AssertionError("reference target not acquired");
                        PatrolCases.candidate.refreshPositionAndAngles(g.entity.getX()+18,64,g.entity.getZ(),0,0);
                    }
                    for(int i=0;i<100;i++){g.patrol.target=PatrolTargets.select(g);r.select();}
                    boolean equal=g.patrol.target==r.getTarget();pass&=equal;
                    rows.add(Events.fields("case",name,"equal",equal,"actual",g.patrol.target==null?null:g.patrol.target.getUuidAsString(),
                        "expected",r.getTarget()==null?null:r.getTarget().getUuidAsString(),"candidate",PatrolCases.candidate.getUuidAsString(),
                        "position",PatrolCases.candidate.getPos().toString(),"native_follow_range",r.getAttributeValue(net.minecraft.entity.attribute.EntityAttributes.GENERIC_FOLLOW_RANGE)));
                    PatrolCases.clear(c);
                }
                pass&=PatrolSocial.run(c,rows);
                Trace.write("patrol-reference-result.json",Trace.gson.toJson(Map.of("status",pass?"PASS":"FAIL","cases",rows,"selection_cycles",100)),false);
            }catch(Throwable error) {
                Trace.write("patrol-reference-result.json",Trace.gson.toJson(Map.of("status","ERROR","error",error.toString(),"cases",rows)),false);
                error.printStackTrace();
            }finally{PatrolCases.clear(c);}
        });
    }
}
