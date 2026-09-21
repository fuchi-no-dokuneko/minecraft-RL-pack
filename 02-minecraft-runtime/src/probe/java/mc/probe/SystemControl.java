package mc.probe;

import mc.runtime.*;
import java.nio.file.*;
import com.google.gson.JsonParser;

public final class SystemControl {
    public static boolean ready(Core c) {
        var path=Path.of("system-authorized.json");
        if(!Files.exists(path))return false;
        try {
            var value=JsonParser.parseString(Files.readString(path)).getAsJsonObject();
            return c.episode.equals(value.get("episode_id").getAsString())&&
                c.actors.all.values().stream().noneMatch(a->Species.controllable(a.species)&&a.session.isEmpty());
        } catch(java.io.IOException e){throw new IllegalStateException(e);}
    }
}
