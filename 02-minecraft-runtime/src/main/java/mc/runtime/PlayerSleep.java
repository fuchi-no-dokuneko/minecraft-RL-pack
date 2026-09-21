package mc.runtime;

import com.google.gson.JsonObject;
import net.minecraft.util.math.BlockPos;

public final class PlayerSleep {
    static int[] position(BlockPos p){return p==null?null:new int[]{p.getX(),p.getY(),p.getZ()};}
    public static JsonObject read(HumanPlayer p) {
        return Events.fields("sleeping",p.isSleeping(),"sleep_ticks",p.getSleepTimer(),
            "bed_position",position(p.getSleepingPosition().orElse(null)),
            "spawn_position",position(p.getSpawnPointPosition()),
            "spawn_dimension",p.getSpawnPointDimension().getValue().toString(),"spawn_yaw",p.getSpawnAngle());
    }
}
