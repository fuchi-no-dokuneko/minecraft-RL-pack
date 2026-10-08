package mc.runtime;

import mc.contracts.WorldPacket;

public final class Boundary {
    final Core core;
    public final DriverTiming timing=new DriverTiming();
    public boolean simulating,failed,incompleteTick,committed;
    public String fault="";
    public Boundary(Core core){this.core=core;}
    public void submit(WorldPacket packet) {
        timing.received(packet.getIdentity().getRequestId());
        core.server.execute(()->{
            if(!failed&&(!core.ready||simulating))core.inbox.add(packet);
            else core.commands.accept(packet);
        });
    }
}
