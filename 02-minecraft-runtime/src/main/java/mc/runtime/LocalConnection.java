package mc.runtime;

import net.minecraft.network.*;
import net.minecraft.network.listener.PacketListener;
import net.minecraft.network.packet.Packet;
import java.net.*;

/** An in-process input endpoint; it never opens a TCP listener. */
public final class LocalConnection extends ClientConnection {
    public LocalConnection() { super(NetworkSide.SERVERBOUND); }
    @Override public boolean isOpen() { return true; }
    @Override public boolean isLocal() { return true; }
    @Override public boolean isChannelAbsent() { return false; }
    @Override public SocketAddress getAddress() { return new InetSocketAddress("127.0.0.1",0); }
    @Override public void send(Packet<?> packet) { }
    @Override public void send(Packet<?> packet,PacketCallbacks callback) { }
    @Override public void send(Packet<?> packet,PacketCallbacks callback,boolean flush) { }
    @Override public <T extends PacketListener> void transitionInbound(NetworkState<T> state,T listener) {
        setInitialPacketListener(listener);
    }
    @Override public void transitionOutbound(NetworkState<?> state) { }
    @Override public void tryDisableAutoRead() { }
}
