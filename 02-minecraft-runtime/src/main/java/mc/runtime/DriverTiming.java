package mc.runtime;

import com.google.gson.JsonObject;
import java.util.concurrent.ConcurrentHashMap;

public final class DriverTiming {
    private final ConcurrentHashMap<String,long[]> requests=new ConcurrentHashMap<>();
    public void received(String id) {
        long now=System.nanoTime();requests.put(id,new long[]{now,now});
    }
    public void accepted(String id) {
        requests.computeIfPresent(id,(key,value)->new long[]{value[0],System.nanoTime()});
    }
    public JsonObject completed(String id,JsonObject result) {
        long[] times=requests.remove(id);if(times==null)return result;
        var copy=result.deepCopy();copy.add("timings",Events.fields(
            "driver_queue_ms",(times[1]-times[0])/1e6,
            "driver_operation_ms",(System.nanoTime()-times[1])/1e6));
        return copy;
    }
}
