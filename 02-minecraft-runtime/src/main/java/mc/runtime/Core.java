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
    public JsonObject taskDefinition=new JsonObject();
    public RuntimeState savedState;
    public net.minecraft.nbt.NbtCompound pendingRestore;
    public String loadKind="NEW_WORLD";
    public final Rules baseline;
    public Rules rules,resetRules;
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
    public final RegionSnapshots regions=new RegionSnapshots();
    public final TerrainReset terrain=new TerrainReset(this);
    public final RecoveryJournal recovery=new RecoveryJournal(this);
    public final SpawnManager spawns=new SpawnManager(this);
    public final Economy economy=new Economy(this);
    public final SharedStorage storage=new SharedStorage(this);
    public final CameraService cameras=new CameraService(this);
    public final Driver driver;
    public final Commands commands;
    public final Queue<WorldPacket> inbox = new ConcurrentLinkedQueue<>();
    public Core(MinecraftServer server) {
        this.server = server;
        clock = new Clock(this); actors = new Actors(this);
        metrics = new Metrics(this); driver = new Driver(this);
        commands = new Commands(this);
        baseline=Rules.load();rules=baseline;resetRules=baseline;
        events=new Events(this);cycle=new DayCycle(this);randoms=new Randoms(this);
        life=new LifeService(this);souls=new Souls(this);potions=new PotionAbilities(this);damage=new DamageLedger(this);
        stops=new StopRules(this);
        boundary=new Boundary(this);
    }
    public void start() {Readiness.begin(this);}
    public void before() {RuntimeLoop.before(this);}
    public void after() {
        if(!ready)return;
        if (server.getTickManager().shouldTick()) Simulation.finish(this);
        boundary.simulating=false;
        cameras.tick();
    }
    public JsonObject snapshot() {
        return Snapshot.build(this);
    }
    public void close() { try{RuntimeCheckpoint.save(this);}finally{driver.close();} }
}
