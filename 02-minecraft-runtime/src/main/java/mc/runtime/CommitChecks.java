package mc.runtime;

import com.google.gson.*;

final class CommitChecks {
    static void validate(Core c,ActorState a,JsonObject op) {
        String type=op.get("action_type").getAsString();var args=op.getAsJsonObject("args");
        // Shared storage commits before individual actions in this tick.
        if(type.equals("storage"))return;
        boolean respawn=type.equals("player_interact")&&args.get("operation_id").getAsString().equals("respawn");
        if(!a.entity.isAlive()&&!respawn)throw new IllegalArgumentException("ACTOR_DEAD");
        switch(type) {
            case "reproduce","purchase" -> {
                EconomyStations.check(c,a,args,type.equals("reproduce"));
                if(a.skills.souls<op.getAsJsonObject("prepared").get("cost").getAsInt())
                    throw new IllegalArgumentException("INSUFFICIENT_RESOURCE");
            }
            case "trade_souls","drop_souls" -> {
                int amount=args.get("amount").getAsInt();
                if(a.skills.souls<amount)throw new IllegalArgumentException("INSUFFICIENT_RESOURCE");
                if(type.equals("trade_souls")) {
                    var b=c.actors.require(args.get("recipient_actor_uuid").getAsString());
                    if(a!=b&&(long)b.skills.souls+amount>Integer.MAX_VALUE)throw new IllegalArgumentException("NO_CAPACITY");
                }
            }
            default -> Operations.validate(c,a,op);
        }
    }
}
