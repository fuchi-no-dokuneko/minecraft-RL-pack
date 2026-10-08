package mc.runtime;

import net.minecraft.nbt.*;
import java.util.*;

/** Keep undo records until a clean, flushed checkpoint supersedes them. */
final class RecoveryData {
    NbtCompound value=new NbtCompound();
    final Map<String,Map<String,NbtCompound>> records=new LinkedHashMap<>();
    void load(NbtCompound n) {
        value=n.copy();records.clear();
        merge("terrain_reset",n.getList("terrain_reset",10),"position");
        merge("terrain_schedules",n.getList("terrain_schedules",10),"chunk");
        merge("scene_edits",n.getList("scene_edits",10),"position");
    }
    void merge(String name,NbtList rows,String position) {
        var map=records.computeIfAbsent(name,k->new LinkedHashMap<>());
        for(int i=0;i<rows.size();i++) {
            var n=rows.getCompound(i);String key=n.getString("dimension")+":"+n.getLong(position);
            var saved=map.computeIfAbsent(key,k->n.copy());
            if(name.equals("terrain_schedules"))saved.putBoolean("schedule_changed",true);
        }
    }
    void capture(Core c) {
        merge("terrain_reset",c.terrain.write(),"position");
        merge("terrain_schedules",c.terrain.schedules.write(),"chunk");
        merge("scene_edits",CheckpointScene.write(),"position");
        if(!value.getBoolean("events_captured")&&c.terrain.events.captured) {
            value.putBoolean("events_captured",true);
            value.put("event_baseline",c.terrain.events.baseline.copy());
        }
        value.put("pending_events",new NbtList());
    }
    NbtCompound snapshot() {
        var n=value.copy();
        records.forEach((key,rows)->{var list=new NbtList();rows.values().forEach(row->list.add(row.copy()));n.put(key,list);});
        return n;
    }
    void restore(Core c) {
        var n=snapshot();c.terrain.restoring=true;
        try {
            c.terrain.read(n.getList("terrain_reset",10));c.terrain.schedules.read(n.getList("terrain_schedules",10));
            c.terrain.events.read(n);CheckpointScene.read(c,n.getList("scene_edits",10));
            c.terrain.restore();c.terrain.schedules.restore();c.terrain.events.restore();SceneEdits.restore(c);
        }finally{c.terrain.restoring=false;}
    }
}
