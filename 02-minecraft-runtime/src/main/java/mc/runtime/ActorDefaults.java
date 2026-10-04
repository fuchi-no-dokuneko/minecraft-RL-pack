package mc.runtime;

public final class ActorDefaults {
    public static void initialize(Core c,ActorState a) {
        if(a.entity instanceof HumanPlayer p)HumanTemplate.apply(c,p);
        if(a.species.equals("witch_r")) {
            java.util.Arrays.fill(a.skills.potions,c.scene.equals("castle_smoke")?0:c.rules.integer("initial_potions"));
            a.skills.refill=c.clock.tick+c.rules.ticks("refill_minutes");
        }
    }
}
