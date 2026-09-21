package mc.runtime;

import com.google.gson.JsonArray;
import mc.runtime.mixin.AdvancementRecords;
import java.util.*;

public final class PlayerProgress {
    public static JsonArray read(HumanPlayer player) {
        var result=new JsonArray();
        var entries=new ArrayList<>(((AdvancementRecords)player.getAdvancementTracker()).records().entrySet());
        entries.sort(Comparator.comparing(e->e.getKey().id().toString()));
        for(var entry:entries) {
            var progress=entry.getValue();if(!progress.isAnyObtained())continue;
            var obtained=new TreeSet<String>();progress.getObtainedCriteria().forEach(obtained::add);
            result.add(Events.fields("advancement_id",entry.getKey().id().toString(),
                "done",progress.isDone(),"obtained",obtained));
        }
        return result;
    }
}
