package mc.runtime;

import java.util.Random;

public final class StateRandom extends Random {
    long state;
    public StateRandom(long seed){super(seed);state=(seed^0x5DEECE66DL)&((1L<<48)-1);}
    @Override protected int next(int bits) {
        state=(state*0x5DEECE66DL+0xBL)&((1L<<48)-1);
        return (int)(state>>>(48-bits));
    }
    @Override public synchronized void setSeed(long seed) {
        super.setSeed(seed);state=(seed^0x5DEECE66DL)&((1L<<48)-1);
    }
}
