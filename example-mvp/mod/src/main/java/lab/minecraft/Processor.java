package lab.minecraft;

import lab.minecraft.rpc.Wire;
import java.util.*;
import java.util.concurrent.CompletableFuture;

public final class Processor {
    private final Hub h;
    private final Map<String,CompletableFuture<Wire.Reply>> cache=new LinkedHashMap<>();
    private final Map<String,String> requests=new HashMap<>();
    public Processor(Hub h){this.h=h;}
    private Wire.Reply reply(Wire.Request r,boolean ok,String code,Object data){
        return Wire.Reply.newBuilder().setOk(ok).setCode(code).setTick(h.tick())
            .setRequestId(r.getRequestId()).setDataJson(Json.GSON.toJson(data)).build();
    }
    public CompletableFuture<Wire.Reply> run(String method,Wire.Request r){
        String id=r.getRequestId(),fingerprint=method+r.toString();
        if(cache.containsKey(id)){
            if(!requests.get(id).equals(fingerprint))return CompletableFuture.completedFuture(reply(r,false,"REQUEST_ID_CONFLICT",Map.of()));
            return cache.get(id);
        }
        var future=new CompletableFuture<Wire.Reply>();
        boolean read=Set.of("Observe","GetRegionSnapshot","GetSpawnConfig").contains(method);
        if(!read){cache.put(id,future);requests.put(id,fingerprint);}
        try{
            if(id.isBlank())throw new IllegalArgumentException("MISSING_REQUEST_ID");
            if(r.getExpectedTick()>=0 && r.getExpectedTick()!=h.tick())throw new IllegalArgumentException("TICK_CONFLICT");
            if(method.equals("SetSpawnConfig")&&r.getExpectedTick()<0)throw new IllegalArgumentException("MISSING_EXPECTED_TICK");
            if(method.equals("Step"))h.ticks.step(r.getTicks()).thenAccept(t->future.complete(reply(r,true,"OK",h.observe())));
            else future.complete(reply(r,true,"OK",Dispatch.call(h,method,r)));
        }catch(Exception e){future.complete(reply(r,false,e.getMessage()==null?e.getClass().getSimpleName():e.getMessage(),Map.of()));}
        if(cache.size()>256){String first=cache.keySet().iterator().next();if(cache.get(first).isDone()){cache.remove(first);requests.remove(first);}}
        return future;
    }
}
