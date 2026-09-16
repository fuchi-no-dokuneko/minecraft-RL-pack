package lab.minecraft;

import net.minecraft.network.RegistryByteBuf;
import net.minecraft.network.codec.PacketCodec;
import net.minecraft.network.packet.CustomPayload;
import net.fabricmc.fabric.api.networking.v1.*;

public record ActorSync(String json) implements CustomPayload {
    public static final Id<ActorSync> ID=new Id<>(Registry.id("actor_sync"));
    public static final PacketCodec<RegistryByteBuf,ActorSync> CODEC=new PacketCodec<>(){
        public ActorSync decode(RegistryByteBuf buf){return new ActorSync(buf.readString(262144));}
        public void encode(RegistryByteBuf buf,ActorSync value){buf.writeString(value.json,262144);}
    };
    @Override public Id<? extends CustomPayload> getId(){return ID;}
    public static void init(){PayloadTypeRegistry.playS2C().register(ID,CODEC);}
    public static void send(Hub h){
        var payload=new ActorSync(Json.GSON.toJson(java.util.Map.of("tick",h.tick(),
            "episode_id",h.episode,"probes",RenderProbes.get(h),
            "actors",h.actors().stream().map(ActorSnapshot::get).toList())));
        for(var player:h.server.getPlayerManager().getPlayerList())
            if(ServerPlayNetworking.canSend(player,ID))ServerPlayNetworking.send(player,payload);
    }
}
