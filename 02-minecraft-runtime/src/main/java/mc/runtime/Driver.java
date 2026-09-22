package mc.runtime;

import com.google.gson.JsonObject;
import mc.contracts.*;
import io.grpc.ManagedChannel;
import io.grpc.netty.shaded.io.grpc.netty.*;
import io.grpc.stub.StreamObserver;
import java.io.File;
import java.util.concurrent.*;

public final class Driver implements AutoCloseable {
private final Core core;
private final ScheduledExecutorService network = Executors.newSingleThreadScheduledExecutor();
private ManagedChannel channel;
private volatile StreamObserver<WorldPacket> outbound;
private volatile boolean closed;
public Driver(Core core) { this.core = core; }
public void start() {
    network.execute(this::connect);
    network.scheduleAtFixedRate(()->core.server.execute(()->send("heartbeat","",new JsonObject(),"")),1,1,TimeUnit.SECONDS);
}
private void connect() {
    if (closed) return;
    try {
        var tls = GrpcSslContexts.forClient().trustManager(new File(System.getProperty("mc.ca"))).build();
        var address = new java.net.InetSocketAddress(System.getProperty("mc.host", "127.0.0.1"),
            Integer.getInteger("mc.port", 8443));
        channel = NettyChannelBuilder.forAddress(address).sslContext(tls).overrideAuthority("localhost").build();
        var link=channel;
        var sink = WorldLinkGrpc.newStub(link).connect(new StreamObserver<>() {
            public void onNext(WorldPacket p) { if(p.getKind().equals("command"))core.boundary.submit(p); }
            public void onError(Throwable error) { System.err.println("WORLD_LINK_ERROR "+error);reconnect(); }
            public void onCompleted() { reconnect(); }
        });
        core.server.execute(() -> {
            synchronized(Driver.this) {
                if(closed||channel!=link||link.isShutdown())return;
                sink.onNext(packet("register","",core.snapshot(),""));
                outbound=sink;
            }
        });
    } catch (Exception error) { System.err.println("WORLD_LINK_CONNECT "+error);reconnect(); }
}
private synchronized void reconnect() {
    if (channel != null) channel.shutdownNow();
    outbound = null;
    if (!closed) network.schedule(this::connect, 1, TimeUnit.SECONDS);
}
public synchronized void send(String kind, String operation, JsonObject data, String request) {
    var sink = outbound;
    if (sink == null) return;
    if(kind.equals("result"))data=core.boundary.timing.completed(request,data);
    sink.onNext(packet(kind,operation,data,request));
}
private WorldPacket packet(String kind,String operation,JsonObject data,String request) {
    return WorldPacket.newBuilder().setKind(kind).setOperation(operation)
        .setIdentity(Identity.newBuilder().setWorldUuid(core.worldId).setIncarnation(core.incarnation)
            .setEpisodeId(core.episode).setRequestId(request))
        .setBodyJson(data.toString()).build();
}
public void close() {
    closed = true; network.shutdownNow();
    if (channel != null) channel.shutdownNow();
}
}
