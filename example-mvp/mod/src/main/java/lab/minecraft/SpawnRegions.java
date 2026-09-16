package lab.minecraft;

import com.google.gson.*;
import java.util.*;

public final class SpawnRegions {
    public static JsonObject boxes=new JsonObject();
    public static List<String> priority=new ArrayList<>();
    public static void load(JsonObject q){
        boxes=q.getAsJsonObject("spawn_regions").deepCopy();priority.clear();
        for(var e:boxes.entrySet())check(e.getValue().getAsJsonObject());
        for(var e:q.getAsJsonArray("region_overlap_priority"))priority.add(e.getAsString());
    }
    public static void check(JsonObject box){
        var lo=box.getAsJsonArray("min");var hi=box.getAsJsonArray("max");
        if(lo==null||hi==null||lo.size()!=3||hi.size()!=3)throw new IllegalArgumentException("INVALID_COORDINATES");
        for(int i=0;i<3;i++){
            double a=lo.get(i).getAsDouble(),b=hi.get(i).getAsDouble();
            if(!Double.isFinite(a)||!Double.isFinite(b)||a!=Math.floor(a)||b!=Math.floor(b)||a>b||
                a<(i==1?-64:-48)||b>(i==1?128:47))throw new IllegalArgumentException("COORDINATES_OUT_OF_BOUNDS");
        }
    }
    public static boolean contains(String id,double x,double y,double z){
        if(!boxes.has(id))return false;var box=boxes.getAsJsonObject(id);
        var lo=box.getAsJsonArray("min");var hi=box.getAsJsonArray("max");double[] point={x,y,z};
        for(int i=0;i<3;i++)if(point[i]<lo.get(i).getAsDouble()||point[i]>hi.get(i).getAsDouble())return false;
        return true;
    }
    public static String at(double x,double y,double z){
        var order=new LinkedHashSet<>(priority);order.addAll(boxes.keySet());
        for(String id:order)if(contains(id,x,y,z))return id;
        return "global";
    }
    public static double coordinate(String id,int axis){
        var box=boxes.getAsJsonObject(id);int lo=box.getAsJsonArray("min").get(axis).getAsInt();
        int hi=box.getAsJsonArray("max").get(axis).getAsInt();
        return Math.max(lo,Math.min(hi,(lo+hi)/2+SpawnRandom.nextInt(5)-2));
    }
}
