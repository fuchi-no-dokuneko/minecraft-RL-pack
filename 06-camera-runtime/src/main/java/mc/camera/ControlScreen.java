package mc.camera;

import com.google.gson.JsonObject;
import net.minecraft.client.gui.DrawContext;
import net.minecraft.client.gui.screen.Screen;
import net.minecraft.client.gui.widget.ButtonWidget;
import net.minecraft.text.Text;

public final class ControlScreen extends Screen {
    public ControlScreen(){super(Text.literal("World actor control"));}
    protected void init() {
        int y=55;
        if(InputChannel.state.has("actors"))for(var e:InputChannel.state.getAsJsonArray("actors")) {
            var actor=e.getAsJsonObject();String species=actor.get("species").getAsString();
            if(!species.equals("witch_r")&&!species.equals("human_r"))continue;
            String id=actor.get("actor_uuid").getAsString();
            addDrawableChild(ButtonWidget.builder(Text.literal("Control "+species+" / "+id.substring(0,8)),button->{
                var v=new JsonObject();v.addProperty("actor_uuid",id);InputChannel.send("acquire",v);close();
            }).dimensions(width/2-135,y,270,20).build());y+=25;
        }
        addDrawableChild(ButtonWidget.builder(Text.literal("Release control"),b->{InputChannel.send("release",new JsonObject());close();})
            .dimensions(width/2-135,y,270,20).build());
        addDrawableChild(ButtonWidget.builder(Text.literal("Back"),b->close()).dimensions(width/2-135,y+25,270,20).build());
    }
    public boolean shouldPause(){return false;}
    public void render(DrawContext draw,int x,int y,float delta) {
        renderBackground(draw,x,y,delta);super.render(draw,x,y,delta);
        draw.drawCenteredTextWithShadow(textRenderer,title,width/2,20,0xffffff);
        draw.drawCenteredTextWithShadow(textRenderer,"WASD + mouse | Space jump | F7 step (Shift: 10 ticks)",width/2,height-45,0xffffff);
        draw.drawCenteredTextWithShadow(textRenderer,"Witch: 1/2/3 potion, right click cast, R heal | Human: mouse attack/use, 1-9 slot, E inventory",width/2,height-30,0xffffff);
        String code=InputChannel.state.has("code")?InputChannel.state.get("code").getAsString():"Connecting";
        draw.drawCenteredTextWithShadow(textRenderer,code,width/2,38,0xffdd77);
    }
}
