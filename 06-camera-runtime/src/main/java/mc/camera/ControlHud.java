package mc.camera;

import net.fabricmc.fabric.api.client.rendering.v1.HudRenderCallback;
import net.minecraft.client.MinecraftClient;

public final class ControlHud {
    public static void install() {
        HudRenderCallback.EVENT.register((draw,ticks)->{
            var c=MinecraftClient.getInstance();if(c.world==null)return;
            var a=InputChannel.actor();String line="F6: Actor control | F8: Free camera";
            if(a!=null) {
                line=a.get("species").getAsString()+" | WASD + mouse | F6 release | F7: 1 / F9: 10 ticks";
                if(a.get("species").getAsString().equals("witch_r"))line+=" | "+new String[]{"1 COMMAND","2 REVIVE","3 SUMMON"}[ControlOperations.potion]+" | R heal";
                else line+=" | Space jump/glide | E inventory | G storage | Alt+RMB offhand";
                int x=draw.getScaledWindowWidth()/2,y=draw.getScaledWindowHeight()/2;
                draw.fill(x-4,y,x+5,y+1,0xffffffff);draw.fill(x,y-4,x+1,y+5,0xffffffff);
            }
            if(FreeView.active)line="FREE CAMERA | WASD + mouse | Space up / Shift down | Ctrl fast | F8 return";
            String code=InputChannel.state.has("code")?InputChannel.state.get("code").getAsString():"Connecting";
            if(InputChannel.state.has("feedback"))code+=" | "+InputChannel.state.get("feedback").getAsString();
            if(a!=null) {
                code+=" | HP "+a.get("health")+"/"+a.get("max_health");
                if(a.has("body")) {
                    var body=a.getAsJsonObject("body");
                    code+=" | Air "+body.get("air")+"/"+body.get("max_air");
                    if(body.get("swimming").getAsBoolean())code+=" | Swimming";
                    if(body.get("gliding").getAsBoolean())code+=" | Gliding";
                    boolean asleep=body.has("sleep")&&body.getAsJsonObject("sleep").get("sleeping").getAsBoolean();
                    if(asleep)code+=" | Sleeping: Shift leave bed";
                    if(body.has("fishing"))code+=body.getAsJsonObject("fishing").get("bite").getAsBoolean()?" | Fish: BITE":" | Fish: waiting";
                    if(!asleep&&!body.get("on_ground").getAsBoolean())code+=" | Airborne";
                }
                if(a.has("self_ability")&&a.getAsJsonObject("self_ability").get("drinking").getAsBoolean())
                    code+=" | Drinking: "+a.getAsJsonObject("self_ability").get("remaining_ticks")+" ticks";
            }
            draw.fill(4,4,Math.max(c.textRenderer.getWidth(line),c.textRenderer.getWidth(code))+16,31,0xb0000000);
            draw.drawTextWithShadow(c.textRenderer,line,10,8,0xffffff);
            draw.drawTextWithShadow(c.textRenderer,code,10,19,0xffdd77);
        });
    }
}
