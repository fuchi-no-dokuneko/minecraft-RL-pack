package mc.runtime;

import com.google.gson.JsonObject;
import mc.contracts.*;
import io.grpc.ManagedChannel;
import io.grpc.netty.shaded.io.grpc.netty.*;
import java.io.File;

final class DriverWire {
    static ManagedChannel channel() throws Exception {
        var tls=GrpcSslContexts.forClient().trustManager(new File(System.getProperty("mc.ca"))).build();
        var address=new java.net.InetSocketAddress(System.getProperty("mc.host","127.0.0.1"),Integer.getInteger("mc.port",8443));
        return NettyChannelBuilder.forAddress(address).sslContext(tls).overrideAuthority("localhost").build();
    }
    static WorldPacket packet(Core c,String kind,String operation,JsonObject data,String request) {
        return WorldPacket.newBuilder().setKind(kind).setOperation(operation)
            .setIdentity(Identity.newBuilder().setWorldUuid(c.worldId).setIncarnation(c.incarnation)
                .setEpisodeId(c.episode).setRequestId(request)).setBodyJson(data.toString()).build();
    }
}
