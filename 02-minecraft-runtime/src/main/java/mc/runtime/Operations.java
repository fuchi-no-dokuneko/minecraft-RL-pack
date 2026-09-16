package mc.runtime;

import com.google.gson.JsonObject;

public final class Operations {
    public static void validate(Core c,ActorState a,JsonObject op) {
        String type=op.get("action_type").getAsString();var args=op.getAsJsonObject("args");
        switch(type) {
            case "use_self_ability" -> WitchSelf.validate(a,args);
            case "set_patrol" -> PatrolConfig.validate(c,a,args);
            case "fire_tnt" -> TntCannon.validate(c,a);
            case "player_interact" -> PlayerItems.validate(a,args);
            case "storage" -> c.storage.validate(a,op);
            case "reproduce","purchase" -> c.economy.validate(a,op);
            case "cast_potion" -> c.potions.validate(a,args);
            case "attack" -> PlayerCombat.validate(c,a,args);
            case "drop_souls","trade_souls" -> SoulActions.validate(c,a,type,args);
            default -> throw new IllegalArgumentException("ACTION_UNSUPPORTED");
        }
    }
    public static void run(Core c,ActorState a) {
        var op=a.skills.operation;if(op==null)return;a.skills.operation=null;
        var args=op.getAsJsonObject("args");
        switch(op.get("action_type").getAsString()) {
            case "use_self_ability" -> WitchSelf.start(c,a,args);
            case "set_patrol" -> PatrolConfig.apply(c,a,args);
            case "fire_tnt" -> TntCannon.fire(c,a);
            case "player_interact" -> PlayerItems.run(c,a,args);
            case "storage" -> c.storage.event(a,op);
            case "reproduce","purchase" -> c.economy.run(a,op);
            case "cast_potion" -> c.potions.cast(a,args);
            case "attack" -> PlayerCombat.attack(c,a,args);
            case "trade_souls","drop_souls" -> SoulActions.run(c,a,op.get("action_type").getAsString(),args);
        }
    }
}
