package mc.probe;

import mc.runtime.*;
import com.google.gson.*;
import java.io.InputStreamReader;
import java.nio.charset.StandardCharsets;

public final class SystemFixture {
    public static void reset(Core c) {
        var stream=SystemFixture.class.getResourceAsStream("/system-fixture.json");
        var args=JsonParser.parseReader(new InputStreamReader(stream,StandardCharsets.UTF_8)).getAsJsonObject();
        var blocks=new JsonArray();
        for(int[] center:new int[][]{{-15,12},{14,-13},{14,12}})
            for(int x=center[0]-1;x<=center[0]+1;x++)for(int z=center[1]-1;z<=center[1]+1;z++)
                if(x!=center[0]||z!=center[1])for(int y=64;y<68;y++)blocks.add(Events.fields("x",x,"y",y,"z",z,"block","minecraft:glass"));
        for(int x=-1;x<8;x++)for(int z:new int[]{-13,-11})blocks.add(Events.fields("x",x,"y",64,"z",z,"block","minecraft:stone"));
        blocks.add(Events.fields("x",-1,"y",64,"z",-12,"block","minecraft:stone"));
        blocks.add(Events.fields("x",0,"y",64,"z",-12,"block","minecraft:water"));
        args.getAsJsonObject("config").add("scene_blocks",blocks);Reset.apply(c,args);
        for(var a:c.actors.all.values())if(Species.controllable(a.species)) {
            if(!a.session.isEmpty())Ownership.apply(c,"ReleaseActor",Events.fields("actor_uuid",a.id,"actor_session_id",a.session,"next_mode","EXTERNAL_WAIT"));
            Ownership.apply(c,"AcquireActor",Events.fields("actor_uuid",a.id,"actor_session_id",a.id));
        }
    }
}
