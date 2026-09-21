package mc.camera;

import com.google.gson.*;
import net.minecraft.client.MinecraftClient;
import net.minecraft.client.gui.DrawContext;
import net.minecraft.client.gui.widget.TextFieldWidget;
import net.minecraft.text.Text;
import java.util.Locale;
import org.lwjgl.glfw.GLFW;

public final class RecipeFilters {
    static final String[] CATEGORIES={"all","building","equipment","redstone","misc"};
    String[] categories=CATEGORIES;
    final TextFieldWidget search=new TextFieldWidget(MinecraftClient.getInstance().textRenderer,0,0,120,16,Text.literal("Search recipes"));
    int category,left,top;boolean craftable;
    public RecipeFilters(){search.setMaxLength(64);search.setPlaceholder(Text.literal("Search recipes"));}
    public void configure(JsonObject view) {
        categories=view.has("furnace")&&!view.get("furnace").isJsonNull()?new String[]{"all","food","blocks","misc"}:CATEGORIES;
        if(category>=categories.length)category=0;
    }
    public JsonArray apply(JsonArray source) {
        var out=new JsonArray();String q=search.getText().strip().toLowerCase(Locale.ROOT);
        for(var e:source) {
            var r=e.getAsJsonObject();
            if(craftable&&!r.get("craftable").getAsBoolean())continue;
            if(category>0&&(!r.has("category")||!r.get("category").getAsString().equals(categories[category])))continue;
            if(q.isEmpty()){out.add(r);continue;}
            String text=r.get("recipe_id").getAsString()+" "+InventoryDrawing.decode(r.getAsJsonObject("stack")).getName().getString();
            if(text.toLowerCase(Locale.ROOT).contains(q))out.add(r);
        }
        return out;
    }
    public void draw(DrawContext d,int x,int y,int mx,int my) {
        left=x;top=y;search.setX(x+8);search.setY(y+16);search.render(d,mx,my,0);
        var font=MinecraftClient.getInstance().textRenderer;
        d.fill(x+6,y+36,x+130,y+50,0xff858585);
        d.drawText(font,"Category: "+categories[category]+" >",x+9,y+39,0xffffff,false);
        d.drawText(font,(craftable?"[x]":"[ ]")+" Craftable only",x+8,y+56,0x303030,false);
    }
    public boolean click(double x,double y) {
        if(search.mouseClicked(x,y,0)){search.setFocused(true);return true;}
        search.setFocused(false);
        if(x<left+6||x>=left+130)return false;
        if(y>=top+36&&y<top+50){category=(category+1)%categories.length;return true;}
        if(y>=top+52&&y<top+66){craftable=!craftable;return true;}
        return false;
    }
    public boolean key(int key,int scan,int mods) {
        if(!search.isFocused()||key==GLFW.GLFW_KEY_ESCAPE||key==GLFW.GLFW_KEY_F7||key==GLFW.GLFW_KEY_F9)return false;
        search.keyPressed(key,scan,mods);return true;
    }
}
