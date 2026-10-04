package mc.runtime;

import com.google.gson.*;
import java.util.*;

public final class ActorLayout {
    public static JsonArray defaults(Core c) {
        var out=new JsonArray();
        String[] kinds=c.scene.equals("gameplay")?
            new String[]{"witch_r","human_r","human_s","skeleton_r","zombie_r","creeper_r"}:new String[]{"witch_r"};
        double[] xs={.5,-3,3,-7,7,10};
        for(int i=0;i<kinds.length;i++) {
            double[] p=c.scene.equals("castle_smoke")?CastleTemplate.start(c.seed):new double[]{xs[i],-14.5};
            var origin=WorldSettings.origin(c.rules);
            out.add(Events.fields("key",kinds[i],"species",kinds[i],"x",p[0]+origin.getX(),"z",p[1]+origin.getZ()));
        }
        return out;
    }
    public static void validate(JsonArray items,Rules rules) {
        if(items.isEmpty()||items.size()>32)throw new IllegalArgumentException("CONFIG_INVALID");
        Set<String> keys=new HashSet<>();
        for(var item:items) {
            var a=item.getAsJsonObject();String s=a.get("species").getAsString();
            if(!Species.MONSTERS.contains(s)&&!Set.of("human_r","human_s").contains(s))bad();
            if(!keys.add(a.get("key").getAsString()))bad();
            var r=WorldSettings.region(rules,"world_region");
            double x=a.get("x").getAsDouble(),z=a.get("z").getAsDouble();
            double y=a.has("y")?a.get("y").getAsDouble():WorldSettings.ground(rules);
            if(!Double.isFinite(x+z+y)||!r.contains(x,y,z)||x<r.xmin()+.3||x>r.xmax()-.3||z<r.zmin()+.3||z>r.zmax()-.3)bad();
            if(a.has("souls")) {
                double n=a.get("souls").getAsDouble();if(n<0||n>Integer.MAX_VALUE||n%1!=0)bad();
            }
            for(String k:List.of("yaw","pitch"))if(a.has(k)) {
                double n=a.get(k).getAsDouble();if(!Double.isFinite(n)||(k.equals("pitch")&&Math.abs(n)>90))bad();
            }
            if(a.has("dead")&&!a.getAsJsonPrimitive("dead").isBoolean())bad();
        }
    }
    static void bad(){throw new IllegalArgumentException("CONFIG_INVALID");}
}
