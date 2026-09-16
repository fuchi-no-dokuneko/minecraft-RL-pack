package mc.runtime;

import net.minecraft.server.world.ServerLightingProvider;
import net.minecraft.util.math.ChunkPos;
import java.util.*;
import java.util.concurrent.*;
import java.util.concurrent.atomic.AtomicLong;

public final class LightingWork {
    public interface Access { LightingWork lightingWork(); }
    private final Map<Long,Long> changed=new ConcurrentHashMap<>();
    private final AtomicLong sequence=new AtomicLong();
    private final ThreadLocal<Boolean> fencing=ThreadLocal.withInitial(()->false);
    private CompletableFuture<Void> running=CompletableFuture.completedFuture(null);
    public static LightingWork of(ServerLightingProvider provider) {
        return ((Access)provider).lightingWork();
    }
    public void queued(int x,int z) {
        if(!fencing.get())changed.put(ChunkPos.toLong(x,z),sequence.incrementAndGet());
    }
    public boolean pending(ServerLightingProvider provider) {
        return !changed.isEmpty()||!running.isDone()||running.isCompletedExceptionally()||provider.hasUpdates();
    }
    public void flush(ServerLightingProvider provider) {
        provider.tick();
        if(!running.isDone()||running.isCompletedExceptionally()||changed.isEmpty())return;
        var batch=new HashMap<>(changed);
        var waits=new ArrayList<CompletableFuture<?>>();
        fencing.set(true);
        try {
            for(long key:batch.keySet()) {
                var pos=new ChunkPos(key);waits.add(provider.enqueue(pos.x,pos.z));
            }
        } finally {fencing.remove();}
        running=CompletableFuture.allOf(waits.toArray(CompletableFuture[]::new))
            .thenRun(()->batch.forEach((key,value)->changed.remove(key,value)));
        provider.tick();
    }
}
