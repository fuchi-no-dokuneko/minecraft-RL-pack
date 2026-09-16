package mc.runtime;

import com.google.gson.JsonObject;

public final class Operations {
    public static void validate(Core c,ActorState a,JsonObject op) {
        String type=op.get("action_type").getAsString();var args=op.getAsJsonObject("args");
        switch(type) {
            case "storage" -> c.storage.validate(a,op);
            case "reproduce","purchase" -> c.economy.validate(a,op);
            case "cast_potion" -> c.potions.validate(a,args);
            case "attack" -> PlayerCombat.validate(c,a,args);
            case "drop_souls","trade_souls" -> {
                double n=args.get("amount").getAsDouble();
                if(!Double.isFinite(n)||n<1||n%1!=0||n>Integer.MAX_VALUE)throw new IllegalArgumentException("CONFIG_INVALID");
                if(a.skills.souls<n)throw new IllegalArgumentException("INSUFFICIENT_RESOURCE");
                if(type.equals("trade_souls")) {
                    var b=c.actors.require(args.get("recipient_actor_uuid").getAsString());
                    if((long)b.skills.souls+(long)n>Integer.MAX_VALUE)throw new IllegalArgumentException("NO_CAPACITY");
                }
            }
            default -> throw new IllegalArgumentException("ACTION_UNSUPPORTED");
        }
    }
    public static void run(Core c,ActorState a) {
        var op=a.skills.operation;if(op==null)return;a.skills.operation=null;
        var args=op.getAsJsonObject("args");
        switch(op.get("action_type").getAsString()) {
            case "storage" -> c.storage.event(a,op);
            case "reproduce","purchase" -> c.economy.run(a,op);
            case "cast_potion" -> c.potions.cast(a,args);
            case "attack" -> PlayerCombat.attack(c,a,args);
            case "trade_souls" -> c.souls.transfer(a,c.actors.require(args.get("recipient_actor_uuid").getAsString()),args.get("amount").getAsInt());
            case "drop_souls" -> {
                int count=args.get("amount").getAsInt();a.skills.souls-=count;c.souls.spawn(a.entity.getPos(),count,"drop:"+a.id);
            }
        }
    }
}
