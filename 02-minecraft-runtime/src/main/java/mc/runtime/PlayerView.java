package mc.runtime;

import com.google.gson.*;

public final class PlayerView {
    public static JsonObject read(Core c,HumanPlayer p) {
        var handler=p.currentScreenHandler;var slots=new JsonArray();var layout=new JsonArray();
        for(int i=0;i<handler.slots.size();i++) {
            var slot=handler.getSlot(i);layout.add(Events.fields("slot",i,"x",slot.x,"y",slot.y));
            var stack=handler.getSlot(i).getStack();
            if(!stack.isEmpty())slots.add(Events.fields("slot",i,"stack",ItemData.encode(c,stack)));
        }
        return Events.fields("sync_id",handler.syncId,"selected_slot",p.getInventory().selectedSlot,
            "slot_count",handler.slots.size(),"slots",slots,"layout",layout,"recipes",PlayerRecipes.read(c,p),"furnace",FurnaceView.read(handler),
            "type",handler instanceof net.minecraft.screen.PlayerScreenHandler?"player":net.minecraft.registry.Registries.SCREEN_HANDLER.getId(handler.getType()).toString(),
            "brewing",BrewingView.read(handler),"enchanting",EnchantView.read(p),"merchant",MerchantView.read(c,handler),
            "cursor",handler.getCursorStack().isEmpty()?null:ItemData.encode(c,handler.getCursorStack()));
    }
}
