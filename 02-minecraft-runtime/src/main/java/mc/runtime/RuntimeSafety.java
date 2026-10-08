package mc.runtime;

/** Cover callbacks outside the command preflight exception boundary. */
public final class RuntimeSafety {
    static void tick(Core c,boolean before) {
        guard(c,()->{if(before)c.before();else c.after();});
    }
    public static void world(Core c,Runnable simulation) {guard(c,simulation);}
    private static void guard(Core c,Runnable operation) {
        if(c.boundary.failed)return;
        var pending=c.clock.pending;
        try{operation.run();}
        catch(RuntimeException error) {
            if(c.clock.pending!=null)pending=c.clock.pending;
            WorldFault.quarantine(c,"WORLD_MUTATION_FAILED",error);
            if(pending!=null)c.commands.reply(pending,WorldFault.result(c,"OUTCOME_UNKNOWN"));
        }
    }
}
