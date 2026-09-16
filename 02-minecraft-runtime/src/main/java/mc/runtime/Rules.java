package mc.runtime;

import com.google.gson.*;
import java.nio.file.*;
import java.util.*;

public final class Rules {
    public final JsonObject data;
    public Rules(JsonObject data) {this.data=data;RuleValidation.check(data);}
    public static Rules load() {
        try {return new Rules(JsonParser.parseString(Files.readString(Path.of("gameplay.json"))).getAsJsonObject());}
        catch(java.io.IOException e){throw new IllegalStateException("CONFIG_MISSING gameplay.json",e);}
    }
    public Rules with(JsonObject args) {
        var next=data.deepCopy();
        for(var e:args.entrySet()) {
            if(!next.has(e.getKey()))throw new IllegalArgumentException("CONFIG_INVALID");
            next.add(e.getKey(),e.getValue().deepCopy());
        }
        return new Rules(next);
    }
    public double number(String key){return data.get(key).getAsDouble();}
    public int integer(String key){return data.get(key).getAsInt();}
    public long ticks(String key){return (long)(number(key)*1200);}
    public boolean flag(String key){return data.get(key).getAsBoolean();}
    public Set<String> strings(String key) {
        Set<String> out=new LinkedHashSet<>();data.getAsJsonArray(key).forEach(v->out.add(v.getAsString()));return out;
    }
}
