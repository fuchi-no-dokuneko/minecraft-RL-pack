package mc.runtime;

public final class Hunger {
    public static void apply(Core core) {
        if(core.rules.flag("hunger_enabled"))return;
        for(var actor:core.actors.all.values())if(actor.entity instanceof HumanPlayer p) {
            var h=p.getHungerManager();h.setFoodLevel(20);h.setExhaustion(0);
        }
    }
}
