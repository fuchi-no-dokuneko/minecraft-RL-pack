package mc.runtime;
import java.util.Set;

public final class Species {
    public static final Set<String> MONSTERS=Set.of("skeleton_r","zombie_r","witch_r","creeper_r");
    public static boolean controllable(String species) {return species.equals("witch_r")||species.equals("human_r");}
}
