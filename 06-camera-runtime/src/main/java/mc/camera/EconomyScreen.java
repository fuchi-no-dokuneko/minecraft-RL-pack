package mc.camera;

import com.google.gson.*;
import net.minecraft.client.MinecraftClient;
import net.minecraft.client.gui.DrawContext;
import net.minecraft.client.gui.screen.Screen;
import net.minecraft.client.gui.widget.*;
import net.minecraft.text.Text;
import net.minecraft.util.math.BlockPos;

public final class EconomyScreen extends Screen {
    final JsonObject station;
    final String actor,lease,episode;
    final InventoryActions actions=new InventoryActions();
    TextFieldWidget amount;
    int left,top;
    EconomyScreen(JsonObject station) {
        super(Text.literal(station.get("kind").getAsString().equals("birth")?"Soul stone birth":"Soul stone equipment"));
        this.station=station.deepCopy();actor=InputChannel.actor().get("actor_uuid").getAsString();
        lease=InputChannel.state.getAsJsonObject("lease").get("actor_session_id").getAsString();
        episode=InputChannel.state.get("episode_id").getAsString();NativeControls.pending=null;
    }
    static boolean open(MinecraftClient c,BlockPos pos) {
        if(!InputChannel.state.has("economy_stations"))return false;
        for(var value:InputChannel.state.getAsJsonArray("economy_stations")) {
            var s=value.getAsJsonObject();var p=s.getAsJsonArray("block_pos");
            if(pos.equals(new BlockPos(p.get(0).getAsInt(),p.get(1).getAsInt(),p.get(2).getAsInt()))) {
                c.setScreen(new EconomyScreen(s));return true;
            }
        }
        return false;
    }
    boolean birth(){return station.get("kind").getAsString().equals("birth");}
    protected void init() {
        left=(width-360)/2;top=(height-230)/2;
        amount=new TextFieldWidget(textRenderer,left+20,top+65,160,20,Text.literal("Soul amount"));
        amount.setMaxLength(9);amount.setTextPredicate(s->s.matches("[0-9]*"));amount.setText("10");
        if(!birth())addDrawableChild(amount);
        addDrawableChild(ButtonWidget.builder(Text.literal(birth()?"Create one person":"Purchase"),b->queue()).dimensions(left+20,top+115,154,20).build());
        addDrawableChild(ButtonWidget.builder(Text.literal("Close"),b->close()).dimensions(left+186,top+115,154,20).build());
    }
    void queue(){EconomyDrawing.queue(this);}
    public boolean shouldPause(){return false;}
    public void tick() {
        if(!InventoryActions.owns(actor,lease)||!episode.equals(InputChannel.state.get("episode_id").getAsString())){close();return;}
        actions.tick();
    }
    public void renderBackground(DrawContext d,int x,int y,float delta){super.renderBackground(d,x,y,delta);EconomyDrawing.draw(this,d);}
    public boolean keyPressed(int key,int scan,int mods){return TickKeys.screen(key,hasShiftDown(),actions)||super.keyPressed(key,scan,mods);}
    public void removed(){EconomyDiagnostics.write(this,false);}
}
