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
    public JsonArray initialActors;
    public final Rules baseline;
    public Rules rules;
    public final Events events;
    public final DayCycle cycle;
    public final Randoms randoms;
    public final LifeService life;
    public final Souls souls;
    public final PotionAbilities potions;
    public final DamageLedger damage;
    public final StopRules stops;
    public final Boundary boundary;
    public final Clock clock;
    public final Actors actors;
    public final Metrics metrics;
    public final Occupancy occupancy=new Occupancy(this);
    public final SnapshotCache snapshots=new SnapshotCache();
    public final Driver driver;
    public final Commands commands;
    public final Queue<WorldPacket> inbox = new ConcurrentLinkedQueue<>();
    public Core(MinecraftServer server) {
        this.server = server;
        clock = new Clock(this); actors = new Actors(this);
        metrics = new Metrics(this); driver = new Driver(this);
        commands = new Commands(this);
        baseline=Rules.load();rules=baseline;
        events=new Events(this);cycle=new DayCycle(this);randoms=new Randoms(this);
        life=new LifeService(this);souls=new Souls(this);potions=new PotionAbilities(this);damage=new DamageLedger(this);
        stops=new StopRules(this);
        boundary=new Boundary(this);
    }
    public void start() {
        Scene.build(server.getOverworld());
        cycle.reset();
    }
    public void before() {
        if(!ready) {
            if(Readiness.complete(this)) {actors.reset();metrics.reset();ready=true;driver.start();}
            return;
        }
        WorldPacket packet;
        while ((packet = inbox.poll()) != null) commands.accept(packet);
        if (server.getTickManager().shouldTick()) {
            boundary.simulating=true;
            clock.tick++;cycle.tick();ReviveSchedule.tick(this);potions.refill();
            for(var actor:List.copyOf(actors.all.values()))Operations.run(this,actor);
            Hunger.apply(this);actors.inputs();actors.simulateHumans();
        }
    }
    public void after() {
        if(!ready)return;
        if (server.getTickManager().shouldTick()) {
            Hunger.apply(this);life.capture();metrics.update();clock.finish();
        }
        boundary.simulating=false;
    }
    public JsonObject snapshot() {
        return Snapshot.build(this);
    }
    public void close() { driver.close(); }
}
