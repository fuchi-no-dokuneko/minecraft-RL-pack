package lab.minecraft;

import java.util.concurrent.CompletableFuture;

public final class TickControl {
    private final Hub h;
    public String mode="FROZEN";
    private long target=-1,last=-1;
    private CompletableFuture<Long> pending;
    private boolean freezeRequested;
    public void requestFreeze(){freezeRequested=true;if(pending==null){mode("FROZEN");freezeRequested=false;}}
    public TickControl(Hub h){this.h=h;h.server.getTickManager().setFrozen(true);}
    public void mode(String value){
        if(pending!=null)throw new IllegalArgumentException("STEP_BUSY");
        if(!java.util.Set.of("FROZEN","PLAY","SPRINT").contains(value))throw new IllegalArgumentException("INVALID_MODE");
        mode=value;h.server.getTickManager().setTickRate(20);
        h.server.getTickManager().setFrozen(!value.equals("PLAY"));
    }
    public CompletableFuture<Long> step(int n){
        if(n<1||n>10000)throw new IllegalArgumentException("INVALID_TICKS");
        if(mode.equals("PLAY")||pending!=null)throw new IllegalArgumentException("NOT_FROZEN");
        target=h.tick()+n;pending=new CompletableFuture<>();
        if(mode.equals("SPRINT"))h.server.getTickManager().startSprint(n);
        else {mode="STEPPING";h.server.getTickManager().step(n);}
        return pending;
    }
    public boolean allowAdvance(){return mode.equals("PLAY")||(pending!=null&&h.tick()<target);}
    public void before(){
        if(h.server.getTickManager().shouldTick()){
            ReplayScript.before(h);
            while(!h.actions.isEmpty())h.actions.remove().run();
            Builtin.tick(h);
        }
    }
    public void after(){
        if(last<0)last=h.tick();
        if(h.tick()!=last){last=h.tick();Spawns.tick(h);Breeding.tick(h);TickTrace.capture(h);}
        ReplayScript.after(h);
        if(pending!=null && h.tick()>=target){
            var done=pending;pending=null;
            var manager=h.server.getTickManager();
            if(manager.isSprinting())((lab.minecraft.mixin.SprintAccess)manager).laboratoryFinishSprint();
            manager.stopStepping();manager.setFrozen(true);
            if(mode.equals("STEPPING"))mode="FROZEN";
            done.complete(h.tick());
        }
        if(freezeRequested&&pending==null){mode("FROZEN");freezeRequested=false;}
    }
}
