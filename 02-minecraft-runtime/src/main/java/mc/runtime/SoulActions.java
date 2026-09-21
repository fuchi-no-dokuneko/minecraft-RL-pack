package mc.runtime;

import com.google.gson.JsonObject;

public final class SoulActions {
    public static void validate(Core c,ActorState a,String type,JsonObject args) {
        double n=args.get("amount").getAsDouble();
        if(!Double.isFinite(n)||n<1||n%1!=0||n>Integer.MAX_VALUE)throw new IllegalArgumentException("CONFIG_INVALID");
        if(a.skills.souls<n)throw new IllegalArgumentException("INSUFFICIENT_RESOURCE");
        if(type.equals("trade_souls")) {
            var b=c.actors.require(args.get("recipient_actor_uuid").getAsString());
            if((long)b.skills.souls+(long)n>Integer.MAX_VALUE)throw new IllegalArgumentException("NO_CAPACITY");
        }
    }
    public static void run(Core c,ActorState a,String type,JsonObject args) {
        int count=args.get("amount").getAsInt();
        if(type.equals("trade_souls"))c.souls.transfer(a,c.actors.require(args.get("recipient_actor_uuid").getAsString()),count);
        else {a.skills.souls-=count;c.souls.spawn(a.entity.getWorld(),a.entity.getPos(),count,"drop:"+a.id);}
    }
}
