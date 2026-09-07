package lab.minecraft;

public record QueuedAction(String actorId,String kind,Runnable operation) implements Runnable {
    @Override public void run(){operation.run();}
}
