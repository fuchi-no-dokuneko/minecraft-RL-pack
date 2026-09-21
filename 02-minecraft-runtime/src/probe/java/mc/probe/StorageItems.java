package mc.probe;

import net.fabricmc.api.ModInitializer;
import net.minecraft.item.Item;
import net.minecraft.registry.*;
import net.minecraft.util.Identifier;
import java.nio.file.*;
import java.util.*;

public final class StorageItems implements ModInitializer {
    public void onInitialize() {
        if(!Files.exists(Path.of("storage-probe.enabled")))return;
        var ids=new ArrayList<String>();
        for(int i=0;i<10000;i++) {
            var id=Identifier.of("mc_storage_probe","item_"+i);
            var item=Registry.register(Registries.ITEM,id,new Item(new Item.Settings()));
            ids.add(Registries.ITEM.getId(item).toString());
        }
        Trace.write("storage-items.json",Trace.gson.toJson(ids),false);
    }
}
