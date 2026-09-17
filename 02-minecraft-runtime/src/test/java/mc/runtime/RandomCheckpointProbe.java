package mc.runtime;

import java.util.Random;

public final class RandomCheckpointProbe {
    static long sample(Random r,int index) {
        return switch(index%3) {
            case 0 -> Double.doubleToLongBits(r.nextDouble());
            case 1 -> r.nextInt(37);
            default -> r.nextLong();
        };
    }
    public static void main(String[] args) {
        for(long seed:new long[]{11,101,Long.MIN_VALUE,Long.MAX_VALUE}) {
            var reference=new Random(seed);var live=new StateRandom(seed);
            for(int i=0;i<1000;i++)if(sample(reference,i)!=sample(live,i))throw new AssertionError("seed sequence");
            var restored=new StateRandom(0);restored.state=live.state;
            for(int i=1000;i<2000;i++) {
                long expected=sample(reference,i);
                if(expected!=sample(live,i)||expected!=sample(restored,i))throw new AssertionError("restored sequence");
            }
        }
        System.out.println("GAMEPLAY_RANDOM_NATIVE_JAVA_SEQUENCE_RESTORE_PASS");
    }
}
