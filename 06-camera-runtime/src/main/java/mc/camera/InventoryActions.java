package mc.camera;

import com.google.gson.*;

public final class InventoryActions {
    JsonObject pending;
    String waiting="";
    public static boolean owns(String actor,String lease) {
        return InputChannel.active()&&InputChannel.actor().get("actor_uuid").getAsString().equals(actor)&&
            InputChannel.state.getAsJsonObject("lease").get("actor_session_id").getAsString().equals(lease);
    }
    public boolean busy(){return pending!=null||!waiting.isEmpty();}
    public void queue(JsonObject operation){acknowledge();if(!busy())pending=operation;}
    public void click(JsonObject view,int slot,int button,boolean shift) {
        acknowledge();
        if(busy())return;
        pending=ControlAim.player("slot_click");var args=pending.getAsJsonObject("args");
        args.add("sync_id",view.get("sync_id"));args.addProperty("slot",slot);
        args.addProperty("button",button);args.addProperty("slot_action",shift?"QUICK_MOVE":"PICKUP");
    }
    private void acknowledge() {
        var state=InputChannel.state;
        if(state.has("receipt")) {
            var receipt=state.getAsJsonObject("receipt");
            if(receipt.has("input_id")&&!receipt.get("input_id").isJsonNull()&&waiting.equals(receipt.get("input_id").getAsString())&&
                (!receipt.get("code").getAsString().equals("OK")||state.get("tick").getAsLong()>=receipt.get("applied_tick").getAsLong()))waiting="";
        }
    }
    public void tick() {
        acknowledge();
        if(pending!=null&&InputChannel.state.get("mode").getAsString().equals("PLAY"))send(0);
    }
    public void send(int ticks) {
        acknowledge();
        if(!waiting.isEmpty()||!InputChannel.active())return;
        var value=new JsonObject();value.add("actor_session_id",InputChannel.state.getAsJsonObject("lease").get("actor_session_id"));
        var frame=new JsonObject();boolean operation=pending!=null;
        if(operation)frame.add("operation",pending);
        value.add("frame",frame);if(ticks>0)value.addProperty("step_ticks",ticks);
        String id=InputChannel.send("input",value);
        if(!id.isEmpty()){if(operation)waiting=id;pending=null;}
    }
}
