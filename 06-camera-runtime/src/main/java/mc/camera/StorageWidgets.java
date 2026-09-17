package mc.camera;

import net.minecraft.client.MinecraftClient;
import net.minecraft.client.gui.DrawContext;

public final class StorageWidgets {
    public static void install(StorageScreen s) {
        s.left=(s.width-496)/2;s.top=(s.height-232)/2;
        s.button("Previous",16,()->s.data.turn(-1));s.button("Next",96,()->s.data.turn(1));
        s.button("Refresh",176,()->s.data.request(0,false));s.button("Close",400,s::close);
    }
    public static boolean valid(StorageScreen s) {
        return InputChannel.actor()!=null&&s.actor.equals(InputChannel.actor().get("actor_uuid").getAsString())&&
            s.lease.equals(InputChannel.state.getAsJsonObject("lease").get("actor_session_id").getAsString())&&
            s.episode.equals(InputChannel.state.get("episode_id").getAsString());
    }
    public static void draw(StorageScreen s,DrawContext d,int x,int y) {
        var a=InputChannel.actor();if(a==null)return;s.grid.update(a,s.data);
        int l=s.left,t=s.top;var text=MinecraftClient.getInstance().textRenderer;
        d.fill(l,t,l+496,t+232,0xee282b30);
        d.drawCenteredTextWithShadow(text,"Shared storage / "+InputChannel.state.get("world_uuid").getAsString().substring(0,8),s.width/2,t-22,0xffffff);
        d.drawTextWithShadow(text,"World stock: click to withdraw",l+16,t+10,0xffffff);
        d.drawTextWithShadow(text,"Your items: click to deposit",l+264,t+10,0xffffff);
        String status=s.data.code;
        if(s.data.ready())status=(s.data.enabled()?"Enabled":"Disabled")+" | Page "+(s.data.cursor()/45+1)+" | "+s.data.page.get("total_items")+" kinds | tick "+s.data.page.get("tick");
        d.drawTextWithShadow(text,status,l+16,t+155,0xffdd77);
        d.drawTextWithShadow(text,"human_r / "+s.actor.substring(0,8),l+264,t+137,0xffffff);
        d.drawTextWithShadow(text,InputChannel.state.get("feedback").getAsString(),l+264,t+166,0xffdd77);
        String hint=s.actions.busy()?"Queued / waiting | F7 to apply":"Click: 1 | Shift-click: stack | F7: step | G/Esc: close";
        d.drawCenteredTextWithShadow(text,hint,s.width/2,t+210,0xffffff);
        s.grid.draw(d,l,t,x,y);StorageDiagnostics.write(s,true);
    }
}
