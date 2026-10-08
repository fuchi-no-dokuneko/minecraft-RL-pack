package mc.runtime;

/** Cover callbacks outside the command preflight exception boundary. */
final class RuntimeSafety {
    static void tick(Core c,boolean before) {
        if(c.boundary.failed)return;
        var pending=c.clock.pending;
        try{if(before)c.before();else c.after();}
        catch(RuntimeException error) {
            if(c.clock.pending!=null)pending=c.clock.pending;
            WorldFault.quarantine(c,"WORLD_MUTATION_FAILED",error);
            if(pending!=null)c.commands.reply(pending,WorldFault.result(c,"OUTCOME_UNKNOWN"));
        }
    }
}
