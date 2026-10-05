package mc.probe;

import mc.runtime.*;
import net.fabricmc.api.ModInitializer;
import net.fabricmc.fabric.api.event.lifecycle.v1.ServerTickEvents;
import java.util.*;

public final class TntObjectProbe implements ModInitializer {
    boolean done;
    public void onInitialize() {
        if(!Boolean.getBoolean("mc.probe.tnt_objects"))return;
        ServerTickEvents.END_SERVER_TICK.register(s->{
            if(done||!RuntimeProbe.ready())return;done=true;
            var c=RuntimeMod.active;var rows=new ArrayList<Object>();
            var out=new LinkedHashMap<String,Object>();out.put("cases",rows);
            out.put("scope","Native frozen-boundary collision/explosion; tick flight tested separately");
            try {
                for(String kind:TntObjectCase.kinds)for(int speed:new int[]{2,8})
                    rows.add(TntObjectCase.run(c,kind,speed));
                out.put("status","PASS");
            }catch(Throwable error){out.put("status","FAIL");out.put("error",error.toString());error.printStackTrace();}
            Trace.write("tnt_objects-result.json",Trace.gson.toJson(out),false);
        });
    }
}
