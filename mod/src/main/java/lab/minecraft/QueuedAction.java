package lab.minecraft;

public record QueuedAction(String actorId,Runnable operation) implements Runnable {
    @Override public void run(){operation.run();}
}
