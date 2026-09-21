package mc.camera;

import com.google.gson.JsonObject;
import net.minecraft.client.MinecraftClient;
import net.minecraft.client.gui.DrawContext;

public final class ViewStatus {
    static JsonObject failure;
    public static void clear(){failure=null;}
    public static void unavailable(JsonObject view) {
        unavailable(view,"");
    }
    public static void unavailable(JsonObject view,String reason) {
        LiveView.shown=null;
        if(failure==view)return;
        var state=view.deepCopy();state.addProperty("available",false);
        if(!reason.isEmpty()){state.addProperty("code","OBSERVATION_UNAVAILABLE");state.addProperty("reason",reason);}
        state.add("particle_reset",ViewEpoch.reset.deepCopy());
        if(ViewFile.write(state))failure=view;
    }
    public static boolean draw(DrawContext draw) {
        if(failure==null)return false;
        var c=MinecraftClient.getInstance();
        if(c.currentScreen!=null||ClientFence.pending!=null)return true;
        int w=draw.getScaledWindowWidth(),h=draw.getScaledWindowHeight();
        draw.fill(0,0,w,h,0xff171c24);
        draw.drawCenteredTextWithShadow(c.textRenderer,"Camera target unavailable",w/2,h/2-18,0xffffff);
        draw.drawCenteredTextWithShadow(c.textRenderer,"Press F6 to choose an actor, or F8 for free camera",w/2,h/2,0xffdd77);
        draw.drawCenteredTextWithShadow(c.textRenderer,"Current episode / tick "+failure.get("tick"),w/2,h/2+18,0xaaaaaa);
        return true;
    }
}
