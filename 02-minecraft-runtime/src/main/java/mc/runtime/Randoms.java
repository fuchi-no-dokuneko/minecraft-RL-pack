package mc.runtime;

import java.util.*;

public final class Randoms {
    final Map<String,StateRandom> streams=new HashMap<>();
    final Core core;
    public Randoms(Core core){this.core=core;}
    public Random get(String name){return streams.computeIfAbsent(name,n->new StateRandom(core.seed^((long)n.hashCode()<<32)));}
    public void reset(){streams.clear();}
}
