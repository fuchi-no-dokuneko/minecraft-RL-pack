package mc.runtime;

import com.google.gson.*;

public final class PlayerView {
    public static JsonObject read(Core c,HumanPlayer p) {
        var handler=p.currentScreenHandler;var slots=new JsonArray();
        for(int i=0;i<handler.slots.size();i++) {
            var stack=handler.getSlot(i).getStack();
            if(!stack.isEmpty())slots.add(Events.fields("slot",i,"stack",ItemData.encode(c,stack)));
        }
        return Events.fields("sync_id",handler.syncId,"selected_slot",p.getInventory().selectedSlot,
            "slot_count",handler.slots.size(),"slots",slots,
            "cursor",handler.getCursorStack().isEmpty()?null:ItemData.encode(c,handler.getCursorStack()));
    }
}
