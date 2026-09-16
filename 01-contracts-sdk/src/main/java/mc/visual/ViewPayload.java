package mc.visual;

import net.minecraft.network.RegistryByteBuf;
import net.minecraft.network.codec.*;
import net.minecraft.network.packet.CustomPayload;
import net.minecraft.util.Identifier;

public record ViewPayload(String json) implements CustomPayload {
    public static final Id<ViewPayload> ID=new Id<>(Identifier.of("mc_contracts","camera_view"));
    public static final PacketCodec<RegistryByteBuf,ViewPayload> CODEC=PacketCodec.tuple(PacketCodecs.STRING,ViewPayload::json,ViewPayload::new);
    @Override public Id<? extends CustomPayload> getId(){return ID;}
}
