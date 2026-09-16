package mc.runtime;

import net.minecraft.network.*;
import net.minecraft.network.listener.PacketListener;
import net.minecraft.network.packet.Packet;
import java.net.*;

/** An in-process input endpoint; it never opens a TCP listener. */
public final class LocalConnection extends ClientConnection {
    private PacketListener localListener;
    public LocalConnection() { super(NetworkSide.SERVERBOUND); }
    @Override public boolean isOpen() { return true; }
    @Override public boolean isLocal() { return true; }
    @Override public boolean isChannelAbsent() { return false; }
    @Override public SocketAddress getAddress() { return new InetSocketAddress("127.0.0.1",0); }
    @Override public void send(Packet<?> packet) { }
    @Override public void send(Packet<?> packet,PacketCallbacks callback) { }
    @Override public void send(Packet<?> packet,PacketCallbacks callback,boolean flush) { }
    @Override public void flush() { }
    @Override public void submit(java.util.function.Consumer<ClientConnection> action) { action.accept(this); }
    @Override public <T extends PacketListener> void transitionInbound(NetworkState<T> state,T listener) {
        localListener=listener;
    }
    @Override public void setInitialPacketListener(PacketListener listener) { localListener=listener; }
    @Override public PacketListener getPacketListener() { return localListener; }
    @Override public void transitionOutbound(NetworkState<?> state) { }
    @Override public void tryDisableAutoRead() { }
}
