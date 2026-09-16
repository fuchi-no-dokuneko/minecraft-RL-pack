package mc.runtime;

import com.google.gson.*;
import mc.contracts.WorldPacket;
import net.minecraft.server.MinecraftServer;
import java.util.*;
import java.util.concurrent.ConcurrentLinkedQueue;

public final class Core {
    public final MinecraftServer server;
    public final String worldId = System.getProperty("mc.world");
    public final long incarnation = Long.getLong("mc.incarnation", 1);
    public String episode = UUID.randomUUID().toString();
    public String scene="castle_smoke";
    public boolean ready;
    public long seed=11;
    public final Clock clock;
    public final Actors actors;
    public final Metrics metrics;
    public final Driver driver;
    public final Commands commands;
    public final Queue<WorldPacket> inbox = new ConcurrentLinkedQueue<>();
    public Core(MinecraftServer server) {
        this.server = server;
        clock = new Clock(this); actors = new Actors(this);
        metrics = new Metrics(this); driver = new Driver(this);
        commands = new Commands(this);
    }
    public void start() {
        Scene.build(server.getOverworld());
    }
    public void before() {
        if(!ready) {
            if(Readiness.complete(this)) {actors.reset();metrics.reset();ready=true;driver.start();}
            return;
        }
        WorldPacket packet;
        while ((packet = inbox.poll()) != null) commands.accept(packet);
        if (server.getTickManager().shouldTick()) {actors.inputs();actors.simulateHumans();}
    }
    public void after() {
        if(!ready)return;
        if (server.getTickManager().shouldTick()) {
            clock.tick++; metrics.update(); clock.finish();
        }
    }
    public JsonObject snapshot() {
        var s = new JsonObject();
        s.addProperty("world_uuid", worldId); s.addProperty("incarnation", incarnation);
        s.addProperty("episode_id", episode); s.addProperty("tick", clock.tick);
        s.addProperty("snapshot_id", UUID.randomUUID().toString());
        s.addProperty("ready", ready); s.addProperty("mode", clock.mode);
        s.add("required_chunks",Readiness.chunks());s.add("ready_chunks",Readiness.chunks());
        s.add("actors", actors.snapshot()); s.add("visited_cells", metrics.visited());
        s.addProperty("castle_blocks", Scene.structure.size());
        var coverage = new JsonObject(); coverage.addProperty("actors", "COMPLETE");
        coverage.addProperty("blocks", "PENDING"); s.add("coverage", coverage);
        return s;
    }
    public void close() { driver.close(); }
}
