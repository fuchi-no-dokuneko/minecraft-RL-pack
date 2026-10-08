package mc.runtime;

/** Wall-clock link health; world changes remain on the game thread. */
final class DriverLiveness {
    final Core core;
    volatile long reply=System.nanoTime();
    volatile boolean expired,pendingLoss;
    DriverLiveness(Core c){core=c;}
    void received(){reply=System.nanoTime();expired=false;}
    boolean expired() {
        if(expired||System.nanoTime()-reply<5_000_000_000L)return false;
        expired=true;pendingLoss=true;return true;
    }
    void boundary() {
        if(!pendingLoss||!core.ready||core.clock.pending!=null||core.boundary.simulating||ResetCommand.busy())return;
        pendingLoss=false;
        try {
            int released=0;
            for(var actor:core.actors.all.values())if(!actor.session.isEmpty()) {
                Actors.clear(actor);actor.session="";actor.source="EXTERNAL_WAIT";released++;
            }
            core.clock.mode="FROZEN";
            core.server.getTickManager().stopStepping();core.server.getTickManager().setFrozen(true);
            core.server.getTickManager().step();
            core.events.emit("WORLD_LINK_EXPIRED",Events.fields("released_actors",released));
        }catch(RuntimeException e){WorldFault.quarantine(core,"WORLD_MUTATION_FAILED",e);}
    }
}
