package mc.camera;

import com.google.gson.*;

public final class StorageData {
    final String lease;
    JsonObject page=new JsonObject();
    String waiting="",code="Loading";
    public StorageData(String lease){this.lease=lease;request(0,false);}
    public void request(int cursor,boolean sameSnapshot) {
        var args=new JsonObject();args.addProperty("actor_session_id",lease);args.addProperty("cursor",cursor);
        if(sameSnapshot&&page.has("snapshot_id"))args.add("snapshot_id",page.get("snapshot_id"));
        waiting=InputChannel.send("storage_query",args);code="Loading";
    }
    public void tick() {
        var state=InputChannel.state;
        if(waiting.isEmpty()||!state.has("storage"))return;
        var value=state.getAsJsonObject("storage");
        if(!value.has("input_id")||!waiting.equals(value.get("input_id").getAsString()))return;
        page=value;waiting="";code=page.get("code").getAsString();
    }
    public boolean ready(){return waiting.isEmpty()&&code.equals("OK");}
    public boolean enabled(){return ready()&&page.get("enabled").getAsBoolean();}
    public int cursor(){return page.has("cursor")?page.get("cursor").getAsInt():0;}
    public void turn(int direction) {
        if(!ready())return;
        if(direction<0&&cursor()>0)request(Math.max(0,cursor()-45),true);
        if(direction>0&&page.has("next_cursor")&&!page.get("next_cursor").isJsonNull())
            request(page.get("next_cursor").getAsInt(),true);
    }
}
