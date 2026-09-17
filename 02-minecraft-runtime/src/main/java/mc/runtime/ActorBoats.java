package mc.runtime;

import net.minecraft.entity.Entity;
import net.minecraft.entity.vehicle.BoatEntity;

public final class ActorBoats {
    public static boolean driven(Entity e) {
        return RuntimeMod.active!=null&&e instanceof BoatEntity boat&&!boat.getWorld().isClient&&
            boat.getControllingPassenger() instanceof HumanPlayer p&&RuntimeMod.active.actors.find(p)!=null;
    }
    public static void inputs(BoatEntity boat) {
        var p=(HumanPlayer)boat.getControllingPassenger();
        boat.setInputs(p.sidewaysSpeed>.01f,p.sidewaysSpeed<-.01f,p.forwardSpeed>.01f,p.forwardSpeed<-.01f);
    }
}
