package mc.runtime;

import net.minecraft.util.math.Vec3d;
import com.google.gson.*;

public final class SkillState {
    public int[] potions=new int[3];
    public long refill,commandUntil,tntReady;
    public Vec3d commandTarget;
    public String path="IDLE",deathId="",requestId="",commandEvent="",commandDimension="";
    public JsonObject operation;
    public int souls;
    public JsonObject json() {
        return Events.fields("potions",Events.fields("COMMAND",potions[0],"REVIVE",potions[1],"SUMMON",potions[2]),
            "next_refill_tick",refill,"tnt_ready_tick",tntReady,"soul_balance",souls,"death_id",deathId,
            "command_target",commandTarget==null?null:new double[]{commandTarget.x,commandTarget.y,commandTarget.z},
            "command_until",commandUntil,"command_dimension",commandDimension,"command_source_event_id",commandEvent,"path_status",path);
    }
}
