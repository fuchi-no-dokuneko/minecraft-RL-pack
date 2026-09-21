package mc.runtime;

import com.google.gson.*;

public final class DistanceQuery {
    static JsonObject actor(JsonObject snapshot,String id) {
        for(var item:snapshot.getAsJsonArray("actors")) {
            var a=item.getAsJsonObject();if(!a.get("actor_uuid").getAsString().equals(id))continue;
            if(!a.get("life_state").getAsString().equals("ALIVE"))throw new IllegalArgumentException("ACTOR_DEAD");
            return a;
        }
        throw new IllegalArgumentException("UNKNOWN_ACTOR");
    }
    static double distance(JsonArray a,JsonArray b) {
        double total=0;for(int i=0;i<3;i++){double d=a.get(i).getAsDouble()-b.get(i).getAsDouble();total+=d*d;}
        return Math.sqrt(total);
    }
    public static JsonObject read(String operation,JsonObject snapshot,JsonObject args) {
        if(operation.equals("DistanceBetween")) {
            var a=actor(snapshot,args.get("actor_a_uuid").getAsString());
            var b=actor(snapshot,args.get("actor_b_uuid").getAsString());
            DistanceScope.pair(args,a,b);
            var x=a.getAsJsonArray("position");var y=b.getAsJsonArray("position");
            return Events.fields("distance",distance(x,y),"position_a",x,"position_b",y,"dimension_id",a.get("dimension_id"));
        }
        var point=args.getAsJsonArray("point");
        if(point.size()!=3)throw new IllegalArgumentException("CONFIG_INVALID");
        for(var n:point)if(!Double.isFinite(n.getAsDouble()))throw new IllegalArgumentException("CONFIG_INVALID");
        var scope=DistanceScope.read(args);JsonObject nearest=null;double best=Double.POSITIVE_INFINITY;
        for(var item:snapshot.getAsJsonArray("actors")) {
            var a=item.getAsJsonObject();var p=a.getAsJsonArray("position");
            if(!a.get("life_state").getAsString().equals("ALIVE")||!scope.dimension().equals(DistanceScope.dimension(a))||!scope.bounds().contains(p)
                ||!a.get("species").equals(args.get("species")))continue;
            double d=distance(p,point);
            if(d<best||d==best&&(nearest==null||a.get("actor_uuid").getAsString().compareTo(nearest.get("actor_uuid").getAsString())<0))
                {best=d;nearest=a;}
        }
        if(nearest==null)throw new IllegalArgumentException("EMPTY_SET");
        return Events.fields("distance",best,"actor_uuid",nearest.get("actor_uuid"),"position",nearest.get("position"),"point",point,"dimension_id",scope.dimension());
    }
}
