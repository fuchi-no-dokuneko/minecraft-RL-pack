package mc.debug;

import java.util.*;
import net.minecraft.client.MinecraftClient;
import net.minecraft.client.gui.DrawContext;

final class DebugHud {
    static Object previous;static int actor=-1,width=-1,height=-1;
    static List<List<String>> pages=List.of();
    static void draw(DrawContext draw) {
        var c=MinecraftClient.getInstance();if(c.world==null)return;
        DebugState.refresh();
        if(!DebugState.enabled){DebugEvidence.write(List.of(),0,0);return;}
        int w=Math.min(c.currentScreen==null?340:220,draw.getScaledWindowWidth()/2-12),h=draw.getScaledWindowHeight();
        if(w<120||h<100)return;
        if(previous!=DebugState.world||actor!=DebugState.actorIndex||width!=w||height!=h) {
            pages=DebugPages.build(c.textRenderer,w-20,Math.max(2,(h-144)/11));
            previous=DebugState.world;actor=DebugState.actorIndex;width=w;height=h;
        }
        int page=Math.floorMod(DebugState.page,Math.max(1,pages.size()));
        var rows=pages.isEmpty()?List.of("Waiting for publisher"):pages.get(page);
        int x=draw.getScaledWindowWidth()-w-6,y=39;
        draw.fill(x,y,x+w,h-37,0xe6161e2b);
        draw.fill(x,y,x+w,y+2,DebugState.world==null?0xffffbb33:0xff44eebb);
        draw.drawTextWithShadow(c.textRenderer,"CAMERA DEBUG | "+(page+1)+"/"+pages.size(),x+10,y+9,0xffffff);
        draw.drawTextWithShadow(c.textRenderer,DebugState.status,x+10,y+21,DebugState.world==null?0xffbb33:0x44eebb);
        int line=y+36;
        for(String row:rows){draw.drawTextWithShadow(c.textRenderer,row,x+10,line,0xe5efff);line+=11;}
        draw.drawTextWithShadow(c.textRenderer,"F10 toggle | F12 page",x+10,h-63,0xffdd77);
        draw.drawTextWithShadow(c.textRenderer,"Shift+F12 actor",x+10,h-51,0xffdd77);
        DebugEvidence.write(rows,page,pages.size());
    }
}
