package mc.runtime;

import java.util.*;

public final class SoulBudget {
    private final Map<String,Long> incoming=new HashMap<>();
    public void clear(){incoming.clear();}
    public void reserve(String sender,String recipient,long balance,long amount) {
        if(sender.equals(recipient))return;
        long total=incoming.getOrDefault(recipient,0L)+amount;
        if(balance+total>Integer.MAX_VALUE)throw new IllegalArgumentException("NO_CAPACITY");
        incoming.put(recipient,total);
    }
}
