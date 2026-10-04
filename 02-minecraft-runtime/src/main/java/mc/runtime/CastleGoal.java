package mc.runtime;

public final class CastleGoal {
    public static boolean eligible(Rules rules,String species) {
        return Species.MONSTERS.contains(species)&&rules.strings("enabled_species").contains(species);
    }
    public static boolean contains(Rules rules,double x,double y,double z) {
        return WorldSettings.region(rules,"target_region").contains(x,y,z);
    }
}
