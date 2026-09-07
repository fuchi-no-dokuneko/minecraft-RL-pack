package lab.minecraft;

import net.minecraft.network.RegistryByteBuf;
import net.minecraft.network.codec.PacketCodec;
import net.minecraft.network.packet.CustomPayload;
import net.fabricmc.fabric.api.networking.v1.*;

public record NativeInput(String json) implements CustomPayload {
    public static final Id<NativeInput> ID=new Id<>(Registry.id("actor_input"));
    public static final PacketCodec<RegistryByteBuf,NativeInput> CODEC=new PacketCodec<>(){
        public NativeInput decode(RegistryByteBuf b){return new NativeInput(b.readString(4096));}
        public void encode(RegistryByteBuf b,NativeInput q){b.writeString(q.json,4096);}
    };
    @Override public Id<? extends CustomPayload> getId(){return ID;}
    public static void init(){
        PayloadTypeRegistry.playC2S().register(ID,CODEC);
        ServerPlayNetworking.registerGlobalReceiver(ID,(q,context)->context.server().execute(()->
            NativeControl.handle(Hub.active,context.player(),q.json())));
    }
}
