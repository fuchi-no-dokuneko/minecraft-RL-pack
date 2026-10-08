package mc.runtime;

public final class DriverHeartbeat {
    public static void tick(Core c) {
        c.driver.liveness.boundary();
        c.driver.send("heartbeat","",new com.google.gson.JsonObject(),"");
        if(c.ready&&!c.boundary.simulating&&c.clock.mode.equals("PLAY")&&!ResetCommand.busy())
            c.driver.send("snapshot","",c.snapshot(),"");
    }
}
