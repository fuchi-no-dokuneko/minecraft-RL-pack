package mc.runtime;

import mc.contracts.WorldPacket;

final class CommandFailure {
    static void reply(Core c,WorldPacket packet,Exception error) {
        if(!c.boundary.failed&&c.boundary.committed)
            WorldFault.quarantine(c,"WORLD_MUTATION_FAILED",new IllegalStateException(error));
        if(c.boundary.failed){c.commands.reply(packet,WorldFault.result(c,"OUTCOME_UNKNOWN"));return;}
        String code=error instanceof IllegalArgumentException?error.getMessage():"CONFIG_INVALID";
        c.commands.reply(packet,Events.fields("code",code,"actual_ticks",0));
    }
}
