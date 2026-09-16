package mc.runtime;

import mc.contracts.WorldPacket;

public final class Boundary {
    final Core core;
    public boolean simulating;
    public Boundary(Core core){this.core=core;}
    public void submit(WorldPacket packet) {
        core.server.execute(()->{
            if(!core.ready||simulating)core.inbox.add(packet);
            else core.commands.accept(packet);
        });
    }
}
