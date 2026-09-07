package lab.minecraft;

public final class SpawnRandom {
    public static long state=712367;
    public static int nextInt(int bound){
        state^=state<<13;state^=state>>>7;state^=state<<17;
        return Math.floorMod(state,bound);
    }
}
