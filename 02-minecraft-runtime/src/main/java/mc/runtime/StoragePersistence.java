package mc.runtime;

public final class StoragePersistence {
    public static void load(SharedStorage storage) {
        var c=storage.core;
        storage.saved=c.server.getOverworld().getPersistentStateManager().getOrCreate(StorageState.type(),"mc_shared_storage");
        var saved=storage.saved;
        if(saved.initialized) {
            c.resetRules=c.baseline.with(Events.fields("initial_stock",saved.initial,"shared_storage_enabled",saved.initialEnabled));
            c.rules=c.resetRules.with(Events.fields("shared_storage_enabled",saved.enabled));
            storage.stock=Stock.read(c,saved.items);
        } else storage.reset(Stock.read(c,c.rules.data.getAsJsonArray("initial_stock")));
    }
    public static void changed(SharedStorage storage) {
        var saved=storage.saved;if(saved==null)return;
        saved.items=storage.stock.json(storage.core);
        saved.enabled=storage.core.rules.flag("shared_storage_enabled");
        saved.initial=storage.core.resetRules.data.getAsJsonArray("initial_stock").deepCopy();
        saved.initialEnabled=storage.core.resetRules.flag("shared_storage_enabled");
        saved.initialized=true;saved.markDirty();
    }
}
