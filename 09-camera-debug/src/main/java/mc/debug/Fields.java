package mc.debug;

import com.google.gson.*;
import java.util.*;

final class Fields {
    static JsonElement at(JsonElement value,String path) {
        for(String key:path.split("\\.")) {
            if(value==null||!value.isJsonObject())return JsonNull.INSTANCE;
            value=value.getAsJsonObject().get(key);
        }
        return value==null?JsonNull.INSTANCE:value;
    }
    static String text(JsonElement value,String path) {
        var item=at(value,path);if(item.isJsonNull())return "n/a";
        return item.isJsonPrimitive()?item.getAsString():item.toString();
    }
    static String vector(JsonElement value,String path) {
        var item=at(value,path);if(!item.isJsonArray())return "n/a";
        var parts=new ArrayList<String>();
        for(var v:item.getAsJsonArray())parts.add(String.format(Locale.ROOT,"%.3f",v.getAsDouble()));
        return String.join(", ",parts);
    }
    static void flatten(JsonElement value,String path,List<String> rows) {
        if(value.isJsonObject()&&!value.getAsJsonObject().isEmpty()) {
            value.getAsJsonObject().entrySet().stream().sorted(Map.Entry.comparingByKey())
                .forEach(e->flatten(e.getValue(),path.isEmpty()?e.getKey():path+"."+e.getKey(),rows));
        } else if(value.isJsonArray()&&!value.getAsJsonArray().isEmpty()) {
            int index=0;for(var item:value.getAsJsonArray())flatten(item,path+"["+(index++)+"]",rows);
        } else rows.add(path+" = "+value);
    }
}
