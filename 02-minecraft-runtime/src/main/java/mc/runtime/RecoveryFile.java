package mc.runtime;

import net.minecraft.nbt.*;
import net.minecraft.util.WorldSavePath;
import java.nio.file.*;
import java.nio.channels.FileChannel;
import java.io.*;

final class RecoveryFile {
    static Path path(Core c) {
        return c.server.getSavePath(WorldSavePath.ROOT).resolve("data/mc_reset_undo.nbt");
    }
    static NbtCompound read(Core c,NbtCompound fallback) {
        var path=path(c);if(!Files.exists(path))return fallback.copy();
        try {
            var n=NbtIo.readCompressed(path,NbtSizeTracker.ofUnlimitedBytes());
            if(n.getInt("recovery_format")!=1||!n.getString("recovery_world").equals(c.worldId))
                throw new IOException("Recovery identity or format mismatch");
            return n;
        }catch(IOException e){throw new UncheckedIOException("RESET_RECOVERY_UNAVAILABLE",e);}
    }
    static void write(Core c,NbtCompound n) {
        var path=path(c);var temp=path.resolveSibling(path.getFileName()+".tmp");
        n.putInt("recovery_format",1);n.putString("recovery_world",c.worldId);
        try {
            Files.createDirectories(path.getParent());NbtIo.writeCompressed(n,temp);
            try(var file=FileChannel.open(temp,StandardOpenOption.WRITE)){file.force(true);}
            Files.move(temp,path,StandardCopyOption.ATOMIC_MOVE,StandardCopyOption.REPLACE_EXISTING);
            try(var directory=FileChannel.open(path.getParent(),StandardOpenOption.READ)){directory.force(true);}
        }catch(IOException e){throw new UncheckedIOException("RESET_RECOVERY_UNAVAILABLE",e);}
    }
}
