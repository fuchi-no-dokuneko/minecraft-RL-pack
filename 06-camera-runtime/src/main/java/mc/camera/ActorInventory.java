package mc.camera;

import com.google.gson.JsonObject;
import net.minecraft.client.MinecraftClient;
import net.minecraft.client.gui.DrawContext;
import net.minecraft.client.gui.screen.Screen;
import net.minecraft.text.Text;
import org.lwjgl.glfw.GLFW;

public final class ActorInventory extends Screen {
    final String actor,lease;
    final InventoryActions actions=new InventoryActions();
    final InventoryDrawing drawing=new InventoryDrawing();
    final RecipePanel recipes=new RecipePanel();
    int left,top;
    static int opened=-1;
    public ActorInventory(){
        super(Text.literal("Actor inventory"));
        actor=InputChannel.actor().get("actor_uuid").getAsString();
        lease=InputChannel.state.getAsJsonObject("lease").get("actor_session_id").getAsString();
        NativeControls.pending=null;
    }
    public static void openContainer(MinecraftClient c,JsonObject actor) {
        if(!actor.has("player_screen"))return;
        var view=actor.getAsJsonObject("player_screen");int id=view.get("sync_id").getAsInt();
        if(id!=opened){opened=id;if(id!=0&&c.currentScreen==null)c.setScreen(new ActorInventory());}
    }
    public boolean shouldPause(){return false;}
    public void tick() {
        if(!InventoryActions.owns(actor,lease)){client.setScreen(null);return;}
        actions.tick();
    }
    public void render(DrawContext draw,int x,int y,float delta) {
        renderBackground(draw,x,y,delta);
        var a=InputChannel.actor();if(a==null||!a.has("player_screen"))return;
        var view=a.getAsJsonObject("player_screen");
        drawing.update(view);left=(width-drawing.width+recipes.width(view))/2;top=(height-drawing.height)/2;
        drawing.draw(draw,left,top,x,y);
        recipes.draw(draw,view,left,top,x,y);
        drawing.heading(draw,title,width,top,actions.busy());
        InventoryDiagnostics.write(true,left,top,view);
    }
    public boolean mouseClicked(double x,double y,int button) {
        var view=InputChannel.actor().getAsJsonObject("player_screen");
        if(ContainerDrawing.click(x-left,y-top,button,view,actions))return true;
        if(button==0&&recipes.click(x,y,hasShiftDown(),view,actions))return true;
        var slot=drawing.at(x-left,y-top);
        if(slot!=null&&button<=1){actions.click(view,slot.id(),button,hasShiftDown());return true;}
        return super.mouseClicked(x,y,button);
    }
    public boolean keyPressed(int key,int scan,int mods) {
        if(recipes.filters.key(key,scan,mods))return true;
        if(key==GLFW.GLFW_KEY_E){close();return true;}
        if(TickKeys.screen(key,hasShiftDown(),actions))return true;
        return super.keyPressed(key,scan,mods);
    }
    public boolean charTyped(char c,int mods){return recipes.filters.search.charTyped(c,mods)||super.charTyped(c,mods);}
    public void close(){NativeControls.pending=ControlAim.player("close_container");super.close();}
    public void removed(){InventoryDiagnostics.write(false,left,top,new JsonObject());}
}
