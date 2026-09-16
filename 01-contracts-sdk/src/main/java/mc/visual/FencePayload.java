package mc.visual;

import net.minecraft.network.RegistryByteBuf;
import net.minecraft.network.codec.*;
import net.minecraft.network.packet.CustomPayload;
import net.minecraft.util.Identifier;

public record FencePayload(String json) implements CustomPayload {
    public static final Id<FencePayload> ID=new Id<>(Identifier.of("mc_contracts","frame_fence"));
    public static final PacketCodec<RegistryByteBuf,FencePayload> CODEC=PacketCodec.tuple(PacketCodecs.STRING,FencePayload::json,FencePayload::new);
    @Override public Id<? extends CustomPayload> getId(){return ID;}
}
