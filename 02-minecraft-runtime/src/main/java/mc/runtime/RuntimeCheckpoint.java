package mc.runtime;

import net.minecraft.nbt.NbtCompound;

public final class RuntimeCheckpoint {
    public static boolean load(Core c) {
        var manager=c.server.getOverworld().getPersistentStateManager();
        c.savedState=manager.getOrCreate(RuntimeState.type(),"mc_runtime_state");
        boolean restore=c.savedState.clean&&!c.savedState.data.isEmpty();
        var data=c.recovery.load(restore,c.savedState.data);
        if(!data.isEmpty()) {
            CheckpointConfig.read(c,data);
            if(restore){c.pendingRestore=data;c.loadKind="CLEAN_RELOAD";}
            else {
                c.loadKind="UNCLEAN_RESET";c.rules=c.resetRules;c.clock.tick=0;c.episode=java.util.UUID.randomUUID().toString();
                c.storage.reset(Stock.read(c,c.rules.data.getAsJsonArray("initial_stock")));
            }
        }
        c.savedState.clean=false;c.savedState.markDirty();manager.save();return restore;
    }
    public static boolean restore(Core c) {
        if(c.pendingRestore==null)return false;
        CheckpointData.read(c,c.pendingRestore);c.pendingRestore=null;
        System.out.println("CHECKPOINT_RESTORED "+c.worldId+" "+c.episode+" "+c.clock.tick);return true;
    }
    public static void save(Core c) {
        if(c.boundary.failed){c.recovery.sync();return;}
        if(!c.ready||c.savedState==null)return;
        c.actors.all.values().forEach(a->{if(a.entity instanceof HumanPlayer p)p.closeHandledScreen();});
        StoragePersistence.changed(c.storage);
        var data=CheckpointData.write(c);
        c.server.saveAll(true,true,true);
        c.savedState.data=data;c.savedState.clean=c.clock.pending==null&&!ResetCommand.busy();
        c.savedState.markDirty();c.server.getOverworld().getPersistentStateManager().save();
        System.out.println("CHECKPOINT_SAVED "+c.worldId+" "+c.episode+" "+c.clock.tick+" clean="+c.savedState.clean);
    }
}
