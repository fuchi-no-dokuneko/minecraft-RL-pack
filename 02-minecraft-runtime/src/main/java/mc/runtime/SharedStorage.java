package mc.runtime;

import com.google.gson.*;
import net.minecraft.item.ItemStack;
import java.util.*;

public final class SharedStorage {
    final Core core;
    Stock stock=new Stock(),staged;
    StorageState saved;
    public final StoragePages pages=new StoragePages();
    final Map<String,List<ItemStack>> inventories=new LinkedHashMap<>();
    boolean pending;
    public SharedStorage(Core core){this.core=core;}
    public void reset(Stock value){stock=value;pending=false;pages.clear();begin();StoragePersistence.changed(this);}
    public void begin(){staged=stock.copy();inventories.clear();}
    public void validate(ActorState actor,JsonObject op) {
        if(!actor.species.equals("human_r"))throw new IllegalArgumentException("ACTOR_KIND_UNSUPPORTED");
        if(!core.rules.flag("shared_storage_enabled"))throw new IllegalArgumentException("FEATURE_DISABLED");
        var args=op.getAsJsonObject("args");
        if(!args.get("human_r_uuid").getAsString().equals(actor.id))throw new IllegalArgumentException("CONTROL_CONFLICT");
        var value=args.getAsJsonObject("item");var type=Stock.type(core,value);int count=value.get("count").getAsInt();
        var inv=inventories.computeIfAbsent(actor.id,k->InventoryTransfer.copy((HumanPlayer)actor.entity));
        switch(args.get("operation").getAsString()) {
            case "deposit" -> {InventoryTransfer.remove(inv,type,count);staged.change(type,count);}
            case "withdraw" -> {staged.change(type,-count);InventoryTransfer.add(inv,type,count);}
            default -> throw new IllegalArgumentException("CONFIG_INVALID");
        }
    }
    public void commit(){pending=!inventories.isEmpty();}
    public void apply() {
        if(!pending)return;pending=false;stock=staged;
        inventories.forEach((id,inv)->InventoryTransfer.apply((HumanPlayer)core.actors.require(id).entity,inv));
        StoragePersistence.changed(this);
    }
    public void event(ActorState actor,JsonObject op) {
        var args=op.getAsJsonObject("args");
        int count=args.getAsJsonObject("item").get("count").getAsInt();
        int delta=args.get("operation").getAsString().equals("withdraw")?count:-count;
        var result=Events.fields("transaction_id",actor.skills.requestId+":"+actor.id,"status","COMMITTED",
            "actor_uuid",actor.id,"shared_storage_id",core.worldId+":shared","operation",args.get("operation"),
            "item",args.get("item"),"resource_delta",0,"actor_delta",new JsonArray(),
            "item_delta",Events.fields("inventory_count",delta,"storage_count",-delta));
        core.economy.transactions.add(core.events.emit("STORAGE",result));
        while(core.economy.transactions.size()>100)core.economy.transactions.removeFirst();
    }
    public JsonObject summary(){return Events.fields("shared_storage_id",core.worldId+":shared",
        "enabled",core.rules.flag("shared_storage_enabled"),"item_kinds",stock.quantities.size());}
}
