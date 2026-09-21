package mc.camera;

import com.google.gson.*;
import net.minecraft.client.MinecraftClient;
import net.minecraft.client.gui.DrawContext;

public final class RecipePanel {
    JsonArray recipes=new JsonArray();
    final RecipeFilters filters=new RecipeFilters();
    static JsonObject state=new JsonObject();
    int page,left,top;
    static final int PAGE=25;
    public RecipePanel(){filters.search.setChangedListener(s->page=0);}
    public int width(JsonObject view){return EnchantDrawing.data(view)==null&&BrewingDrawing.data(view)==null?148:0;}
    public void draw(DrawContext d,JsonObject view,int x,int y,int mouseX,int mouseY) {
        if(width(view)==0){state=new JsonObject();return;}
        filters.configure(view);
        recipes=filters.apply(view.has("recipes")?view.getAsJsonArray("recipes"):new JsonArray());
        page=Math.min(page,Math.max(0,(recipes.size()-1)/PAGE));left=x-148;top=y;
        var text=MinecraftClient.getInstance().textRenderer;
        d.fill(left,top-6,left+136,top+220,0xffc6c6c6);
        d.drawText(text,"Actor recipes",left+8,top+2,0x303030,false);
        filters.draw(d,left,top,mouseX,mouseY);RecipeGrid.draw(d,recipes,page,left,top,mouseX,mouseY);
        d.drawText(text,"<",left+8,top+202,0x303030,false);d.drawText(text,">",left+116,top+202,0x303030,false);
        d.drawCenteredTextWithShadow(text,(page+1)+" / "+Math.max(1,(recipes.size()+24)/25),left+68,top+202,0xffffff);
        state=new JsonObject();state.addProperty("query",filters.search.getText());
        state.addProperty("category",filters.categories[filters.category]);state.addProperty("craftable_only",filters.craftable);
        state.addProperty("page",page);var ids=new JsonArray();recipes.forEach(r->ids.add(r.getAsJsonObject().get("recipe_id")));state.add("recipe_ids",ids);
    }
    public boolean click(double x,double y,boolean all,JsonObject view,InventoryActions actions) {
        if(width(view)==0)return false;
        if(filters.click(x,y)){page=0;return true;}
        if(x<left||x>=left+136||y<top||y>=top+220)return false;
        if(y>=top+196){page=Math.max(0,Math.min(Math.max(0,(recipes.size()-1)/PAGE),page+(x<left+68?-1:1)));return true;}
        int col=(int)(x-left-6)/24,row=(int)(y-top-70)/24,index=page*PAGE+row*5+col;
        if(x<left+6||y<top+70||col>=5||row>=5||index>=recipes.size())return true;
        var r=recipes.get(index).getAsJsonObject();if(!r.get("craftable").getAsBoolean())return true;
        var op=ControlAim.player("fill_recipe");var args=op.getAsJsonObject("args");
        args.add("sync_id",view.get("sync_id"));args.add("recipe_id",r.get("recipe_id"));args.addProperty("craft_all",all);actions.queue(op);return true;
    }
}
