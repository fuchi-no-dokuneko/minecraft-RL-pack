package mc.runtime;

import com.google.gson.*;

public record Region(String dimension,int xmin,int ymin,int zmin,int xmax,int ymax,int zmax) {
    public static Region score(){return WorldSettings.region(RuntimeMod.active.rules,"score_region");}
    public static Region read(Core c,JsonObject args) {
        var r=read(args);Dimensions.world(c,r.dimension());return r;
    }
    public static Region read(JsonObject args) {
        if(!args.has("region"))return score();
        var j=args.getAsJsonObject("region");
        return bounds(j);
    }
    public static Region bounds(JsonObject j) {
        int[] v=new int[6];String[] names={"xmin","ymin","zmin","xmax","ymax","zmax"};
        for(int i=0;i<6;i++) {
            double n=j.get(names[i]).getAsDouble();
            if(!Double.isFinite(n)||n%1!=0||Math.abs(n)>30000000)throw new IllegalArgumentException("CONFIG_INVALID");
            v[i]=(int)n;
        }
        String dimension=j.get("dimension_id").getAsString();
        if(net.minecraft.util.Identifier.tryParse(dimension)==null)throw new IllegalArgumentException("CONFIG_INVALID");
        var r=new Region(dimension,v[0],v[1],v[2],v[3],v[4],v[5]);
        if(r.xmin>=r.xmax||r.ymin>=r.ymax||r.zmin>=r.zmax)throw new IllegalArgumentException("CONFIG_INVALID");
        return r;
    }
    public boolean contains(double x,double y,double z) {
        return x>=xmin&&x<xmax&&y>=ymin&&y<ymax&&z>=zmin&&z<zmax;
    }
    public boolean contains(JsonArray p){return contains(p.get(0).getAsDouble(),p.get(1).getAsDouble(),p.get(2).getAsDouble());}
    public long area(){return (long)(xmax-xmin)*(zmax-zmin);}
    public JsonObject json(){return Events.fields("dimension_id",dimension,"xmin",xmin,"ymin",ymin,
        "zmin",zmin,"xmax",xmax,"ymax",ymax,"zmax",zmax);}
}
