package mc.runtime;

import com.google.gson.JsonObject;

public record DistanceScope(String dimension,Region bounds) {
    public static String dimension(JsonObject actor){return actor.get("dimension_id").getAsString();}
    public static DistanceScope read(JsonObject args) {
        var region=args.has("region")?args.getAsJsonObject("region"):null;
        String id=region!=null?dimension(region):args.has("dimension_id")?dimension(args):"minecraft:overworld";
        if(args.has("dimension_id")&&!dimension(args).equals(id))mismatch();
        Dimensions.world(RuntimeMod.active,id);
        return new DistanceScope(id,region==null?Region.score():Region.bounds(region));
    }
    public static void pair(JsonObject args,JsonObject a,JsonObject b) {
        if(!dimension(a).equals(dimension(b))||args.has("dimension_id")&&!dimension(args).equals(dimension(a)))mismatch();
    }
    static void mismatch(){throw new IllegalArgumentException("DIMENSION_MISMATCH");}
}
