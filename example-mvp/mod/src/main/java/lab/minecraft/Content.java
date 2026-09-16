package lab.minecraft;

import com.google.gson.*;
import java.nio.file.*;

public final class Content {
    private static JsonObject species,lifecycle,items;
    private static JsonArray snapshotFields;
    public static void load(){
        Path root=Path.of(System.getProperty("rl.config","../server/config/content-config"));
        try{
            species=Json.parse(Files.readString(root.resolve("species.json")));
            lifecycle=Json.parse(Files.readString(root.resolve("lifecycle.json")));
            items=Json.parse(Files.readString(root.resolve("items.json")));
            snapshotFields=Json.parse(Files.readString(root.resolve("snapshot_schema.json"))).getAsJsonArray("fields");
        }catch(Exception e){throw new IllegalStateException("CONTENT_LOAD_FAILED",e);}
    }
    public static JsonObject species(String id){
        if(!species.has(id))throw new IllegalArgumentException("UNKNOWN_SPECIES");
        return species.getAsJsonObject(id);
    }
    public static int health(String id,String variant){
        return species(id).getAsJsonObject(variant).get("health").getAsInt();
    }
    public static void abilities(Actor a){
        a.data.abilities.clear();
        for(var value:species(a.data.species_id).getAsJsonArray("abilities"))a.data.abilities.add(value.getAsString());
    }
    public static int value(String section,String field){return lifecycle.getAsJsonObject(section).get(field).getAsInt();}
    public static JsonArray snapshotFields(){return snapshotFields;}
    public static JsonObject item(String name){return items.getAsJsonObject(name);}
    public static double decimal(String section,String field){return lifecycle.getAsJsonObject(section).get(field).getAsDouble();}
}
