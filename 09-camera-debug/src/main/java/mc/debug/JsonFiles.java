package mc.debug;

import com.google.gson.*;
import java.nio.file.*;
import java.util.*;
import java.util.concurrent.TimeUnit;

final class JsonFiles {
    static final Path ROOT=Path.of(System.getProperty("camera.data","."));
    record Entry(long stamp,JsonObject value){}
    static final Map<String,Entry> cache=new HashMap<>();
    static JsonObject read(String name) {
        try {
            var path=ROOT.resolve(name);
            long stamp=Files.getLastModifiedTime(path).to(TimeUnit.NANOSECONDS);
            var old=cache.get(name);if(old!=null&&old.stamp()==stamp)return old.value();
            var value=JsonParser.parseString(Files.readString(path)).getAsJsonObject();
            cache.put(name,new Entry(stamp,value));return value;
        }catch(Exception e){cache.remove(name);return null;}
    }
    static boolean fresh(String name) {
        try{return System.currentTimeMillis()-Files.getLastModifiedTime(ROOT.resolve(name)).toMillis()<2500;}
        catch(Exception e){return false;}
    }
    static void write(String name,JsonObject value) {
        try {
            var path=ROOT.resolve(name);var part=ROOT.resolve(name+".part");
            Files.writeString(part,value.toString());Files.move(part,path,StandardCopyOption.REPLACE_EXISTING);
        }catch(Exception e){System.err.println("DEBUG_WRITE_FAILED "+e.getClass().getSimpleName());}
    }
}
