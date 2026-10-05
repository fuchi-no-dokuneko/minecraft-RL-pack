package mc.debug;

import java.util.*;
import net.minecraft.client.font.TextRenderer;

final class DebugPages {
    static List<List<String>> build(TextRenderer font,int width,int count) {
        var pages=new ArrayList<List<String>>();
        section(pages,"SUMMARY",SummaryRows.read(),font,width,count);
        if(DebugState.actor!=null) {
            var rows=new ArrayList<String>();Fields.flatten(DebugState.actor,"actor",rows);
            section(pages,"ACTOR FIELDS",rows,font,width,count);
        }
        if(DebugState.world!=null) {
            var rows=new ArrayList<String>();Fields.flatten(DebugState.world,"world",rows);
            Fields.flatten(DebugState.feed.get("reward"),"reward",rows);
            section(pages,"WORLD / METRICS / CONFIG",rows,font,width,count);
        }
        return pages;
    }
    static void section(List<List<String>> pages,String title,List<String> source,TextRenderer font,int width,int count) {
        var rows=new ArrayList<String>();
        for(String row:source) {
            while(font.getWidth(row)>width) {
                String part=font.trimToWidth(row,width);if(part.isEmpty())break;
                rows.add(part);row=row.substring(part.length());
            }
            rows.add(row);
        }
        if(rows.isEmpty())rows.add("No matching data available");
        for(int start=0;start<rows.size();start+=count) {
            var page=new ArrayList<String>();page.add(title);
            page.addAll(rows.subList(start,Math.min(rows.size(),start+count)));pages.add(page);
        }
    }
}
