package mc.runtime;

import com.google.gson.*;
import java.util.Random;

public final class Weighted {
    public static JsonElement draw(JsonArray pool,Random random) {
        double total=0;for(var v:pool)total+=v.getAsJsonObject().get("weight").getAsDouble();
        double point=random.nextDouble()*total;
        for(var v:pool) {var row=v.getAsJsonObject();point-=row.get("weight").getAsDouble();
            if(point<0)return row.get("value").deepCopy();}
        return pool.get(pool.size()-1).getAsJsonObject().get("value").deepCopy();
    }
    public static void validate(JsonArray pool) {
        if(pool.isEmpty())throw new IllegalArgumentException("CONFIG_INVALID");
        double total=0;
        for(var v:pool){double n=v.getAsJsonObject().get("weight").getAsDouble();
            if(!Double.isFinite(n)||n<=0)throw new IllegalArgumentException("CONFIG_INVALID");total+=n;}
        if(!Double.isFinite(total))throw new IllegalArgumentException("CONFIG_INVALID");
    }
}
