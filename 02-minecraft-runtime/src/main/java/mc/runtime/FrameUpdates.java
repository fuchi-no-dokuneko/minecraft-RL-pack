package mc.runtime;

import java.util.*;

/** Each audience consumes its own chunk revisions, independent of other views. */
final class FrameUpdates<T> {
    record View(String epoch,Map<Long,Long> chunks) {}
    final Map<String,Map<Long,Long>> revisions=new HashMap<>();
    final Map<T,View> viewers=new WeakHashMap<>();
    long sequence;
    void changed(String dimension,long chunk) {
        revisions.computeIfAbsent(dimension,k->new HashMap<>()).put(chunk,++sequence);
    }
    long version(String dimension,long chunk) {
        return revisions.getOrDefault(dimension,Map.of()).getOrDefault(chunk,0L);
    }
    boolean needed(T viewer,String epoch,String dimension,long chunk) {
        var view=viewers.get(viewer);
        return view==null||!view.epoch.equals(epoch)||
            !Objects.equals(view.chunks.get(chunk),version(dimension,chunk));
    }
    void sent(T viewer,String epoch,String dimension,long chunk) {
        var view=viewers.get(viewer);
        if(view==null||!view.epoch.equals(epoch)) {
            view=new View(epoch,new HashMap<>());viewers.put(viewer,view);
        }
        view.chunks.put(chunk,version(dimension,chunk));
    }
}
