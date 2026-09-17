package mc.runtime;

public final class CastleGoal {
    public static boolean eligible(Rules rules,String species) {
        return Species.MONSTERS.contains(species)&&rules.strings("enabled_species").contains(species);
    }
    public static boolean contains(double x,double y,double z) {
        return x>=0&&x<1&&z>=0&&z<1&&y>=64&&y<66;
    }
}
