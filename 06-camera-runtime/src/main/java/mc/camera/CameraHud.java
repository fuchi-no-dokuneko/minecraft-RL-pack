package mc.camera;

import net.fabricmc.fabric.api.client.rendering.v1.HudRenderCallback;
import net.minecraft.client.MinecraftClient;

public final class CameraHud {
    public static void install() {
        HudRenderCallback.EVENT.register((draw,ticks)->{
            if(!System.getProperty("camera.id","uat").equals("uat"))return;
            if(ViewStatus.draw(draw))return;
            var view=LiveView.shown;if(view==null||MinecraftClient.getInstance().world==null)return;
            String line=view.get("camera_id").getAsString()+" / "+view.getAsJsonObject("camera").get("mode").getAsString();
            String state=view.get("code").getAsString();
            var target=view.getAsJsonObject("camera").get("actor_uuid");
            if(target!=null&&view.has("actors"))for(var item:view.getAsJsonArray("actors")) {
                var a=item.getAsJsonObject();
                if(target.equals(a.get("actor_uuid")))
                    state=a.get("species").getAsString()+" / "+a.get("life_state").getAsString()+" / life "+a.get("life_index").getAsInt();
            }
            String detail=state+" / tick "+view.get("tick").getAsLong();
            if(LiveView.latest!=view)detail+=" / VIEW PENDING";
            var font=MinecraftClient.getInstance().textRenderer;
            int y=draw.getScaledWindowHeight()-29,w=Math.max(font.getWidth(line),font.getWidth(detail))+16;
            draw.fill(4,y-4,4+w,y+23,0xb0000000);
            draw.drawTextWithShadow(font,line,10,y,0xffffff);
            draw.drawTextWithShadow(font,detail,10,y+11,0xffffff);
        });
    }
}
