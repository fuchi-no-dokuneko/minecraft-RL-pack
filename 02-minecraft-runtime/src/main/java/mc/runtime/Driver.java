package mc.runtime;

import com.google.gson.JsonObject;
import mc.contracts.*;
import io.grpc.ManagedChannel;
import io.grpc.stub.StreamObserver;
import java.util.concurrent.*;

public final class Driver implements AutoCloseable {
private final Core core;
private final ScheduledExecutorService network = Executors.newSingleThreadScheduledExecutor();
private volatile ManagedChannel channel;
private volatile StreamObserver<WorldPacket> outbound;
private volatile boolean closed;
final DriverLiveness liveness;
public Driver(Core core) { this.core = core;liveness=new DriverLiveness(core); }
public void start() {
    liveness.received();
    network.execute(this::connect);
    network.scheduleAtFixedRate(()->{
        if(liveness.expired()){var link=channel;if(link!=null)reconnect(link);}
        core.server.execute(()->DriverHeartbeat.tick(core));
    },1,1,TimeUnit.SECONDS);
}
private void connect() {
    if (closed) return;
    try {
        channel=DriverWire.channel();
        var link=channel;
        var sink = WorldLinkGrpc.newStub(link).connect(new StreamObserver<>() {
            public void onNext(WorldPacket p) {
                if(channel!=link)return;liveness.received();
                if(p.getKind().equals("command"))core.boundary.submit(p);
            }
            public void onError(Throwable error) { System.err.println("WORLD_LINK_ERROR "+error);reconnect(link); }
            public void onCompleted() { reconnect(link); }
        });
        core.server.execute(() -> {
            synchronized(Driver.this) {
                if(closed||channel!=link||link.isShutdown())return;
                sink.onNext(DriverWire.packet(core,"register","",DriverProtocol.registration(core),""));
                outbound=sink;
            }
        });
    } catch (Exception error) { System.err.println("WORLD_LINK_CONNECT "+error);reconnect(channel); }
}
private synchronized void reconnect(ManagedChannel expected) {
    if(channel!=expected)return;
    channel=null;outbound=null;
    if(expected!=null)expected.shutdownNow();
    if (!closed) network.schedule(this::connect, 1, TimeUnit.SECONDS);
}
public synchronized void send(String kind, String operation, JsonObject data, String request) {
    var sink = outbound;
    if (sink == null) return;
    if(kind.equals("result"))data=core.boundary.timing.completed(request,data);
    sink.onNext(DriverWire.packet(core,kind,operation,data,request));
}
public void close() {
    closed = true; network.shutdownNow();
    if (channel != null) channel.shutdownNow();
}
}
