package mc.camera;

import com.google.gson.*;
import net.minecraft.client.MinecraftClient;
import net.minecraft.client.gui.DrawContext;
import net.minecraft.client.gui.screen.Screen;
import net.minecraft.client.gui.widget.ButtonWidget;
import net.minecraft.text.Text;
import org.lwjgl.glfw.GLFW;

public final class StorageScreen extends Screen {
    final String actor,lease,episode;
    final StorageData data;
    final InventoryActions actions=new InventoryActions();
    final StorageGrid grid=new StorageGrid();
    String receipt;
    int left,top;
    public StorageScreen() {
        super(Text.literal("Shared storage"));actor=InputChannel.actor().get("actor_uuid").getAsString();
        lease=InputChannel.state.getAsJsonObject("lease").get("actor_session_id").getAsString();
        episode=InputChannel.state.get("episode_id").getAsString();data=new StorageData(lease);
        receipt=InputChannel.state.get("receipt").toString();NativeControls.pending=null;
    }
    public static boolean open(MinecraftClient c,JsonObject a) {
        if(ControlOperations.edge(c.getWindow().getHandle(),GLFW.GLFW_KEY_G)&&c.currentScreen==null&&c.isWindowFocused()&&a.get("species").getAsString().equals("human_r"))c.setScreen(new StorageScreen());
        return c.currentScreen instanceof StorageScreen;
    }
    protected void init(){StorageWidgets.install(this);}
    void button(String text,int x,Runnable action) {
        addDrawableChild(ButtonWidget.builder(Text.literal(text),b->{if(!actions.busy())action.run();}).dimensions(left+x,top+178,76,20).build());
    }
    public boolean shouldPause(){return false;}
    public void tick() {
        if(!StorageWidgets.valid(this)){close();return;}
        actions.tick();data.tick();String now=InputChannel.state.get("receipt").toString();
        if(!now.equals(receipt)&&!actions.busy()){receipt=now;data.request(0,false);}
    }
    public void renderBackground(DrawContext d,int x,int y,float delta) {
        super.renderBackground(d,x,y,delta);StorageWidgets.draw(this,d,x,y);
    }
    public boolean mouseClicked(double x,double y,int button) {
        var slot=grid.at(x-left,y-top);
        if(button==0&&slot!=null&&slot.stack()!=null&&data.enabled()) {
            actions.queue(grid.operation(slot,actor,hasShiftDown()));return true;
        }
        return super.mouseClicked(x,y,button);
    }
    public boolean keyPressed(int key,int scan,int mods) {
        if(key==GLFW.GLFW_KEY_G){ControlOperations.held[key]=true;close();return true;}
        if(key==GLFW.GLFW_KEY_F7){actions.send(hasShiftDown()?10:1);return true;}
        return super.keyPressed(key,scan,mods);
    }
    public void removed(){StorageDiagnostics.write(this,false);}
}
