package mc.runtime;

import java.util.ArrayList;
import io.netty.buffer.Unpooled;
import net.minecraft.network.PacketByteBuf;
import net.minecraft.entity.ai.pathing.*;
import net.minecraft.nbt.*;
import net.minecraft.util.math.BlockPos;

final class PathCheckpoint {
    static NbtCompound write(Path path) {
        var n=new NbtCompound();if(path==null)return n;
        n.putLong("target",path.getTarget().asLong());n.putBoolean("reaches",path.reachesTarget());
        n.putInt("index",path.getCurrentNodeIndex());var nodes=new NbtList();
        for(int i=0;i<path.getLength();i++) {
            var buffer=new PacketByteBuf(Unpooled.buffer());
            try {path.getNode(i).write(buffer);var bytes=new byte[buffer.readableBytes()];buffer.readBytes(bytes);nodes.add(new NbtByteArray(bytes));}
            finally{buffer.release();}
        }
        n.put("nodes",nodes);return n;
    }
    static Path read(NbtCompound n) {
        if(!n.contains("nodes"))return null;
        var nodes=new ArrayList<PathNode>();
        for(var row:n.getList("nodes",7)) {
            var buffer=new PacketByteBuf(Unpooled.wrappedBuffer(((NbtByteArray)row).getByteArray()));
            try{nodes.add(PathNode.fromBuf(buffer));}finally{buffer.release();}
        }
        var path=new Path(nodes,BlockPos.fromLong(n.getLong("target")),n.getBoolean("reaches"));
        path.setCurrentNodeIndex(n.getInt("index"));return path;
    }
}
