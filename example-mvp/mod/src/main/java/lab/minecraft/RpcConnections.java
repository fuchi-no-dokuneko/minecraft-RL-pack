package lab.minecraft;

import io.grpc.*;
import java.util.*;
import lab.minecraft.rpc.Wire;

public final class RpcConnections extends ServerTransportFilter {
    public static final Context.Key<String> KEY=Context.key("rl-connection");
    private static final Attributes.Key<String> ATTR=Attributes.Key.create("rl-connection");
    private static final Map<String,String> owners=new HashMap<>(),policies=new HashMap<>();
    private static String current;
    private final Hub hub;
    public RpcConnections(Hub h){hub=h;}
    @Override public Attributes transportReady(Attributes a){return a.toBuilder().set(ATTR,UUID.randomUUID().toString()).build();}
    @Override public void transportTerminated(Attributes a){
        String id=a.get(ATTR);hub.server.execute(()->disconnect(hub,id));
    }
    public static ServerInterceptor interceptor(){return new ServerInterceptor(){
        public <Q,S> ServerCall.Listener<Q> interceptCall(ServerCall<Q,S> call,Metadata headers,ServerCallHandler<Q,S> next){
            return Contexts.interceptCall(Context.current().withValue(KEY,call.getAttributes().get(ATTR)),call,headers,next);
        }
    };}
    public static void run(String id,Runnable work){current=id;try{work.run();}finally{current=null;}}
    public static void reset(){owners.clear();policies.clear();}
    public static void check(Wire.Request r){
        var q=Json.parse(r.getDataJson());String p=Json.str(q,"disconnect_policy","FROZEN");
        if(!Set.of("FROZEN","BUILTIN").contains(p))throw new IllegalArgumentException("INVALID_DISCONNECT_POLICY");
    }
    public static void bind(Actor a,Wire.Request r){
        var q=Json.parse(r.getDataJson());
        if(q.has("connection_bound")&&q.get("connection_bound").getAsBoolean()){
            owners.put(a.data.lease,current);policies.put(a.data.lease,Json.str(q,"disconnect_policy","FROZEN"));
        }
    }
    public static void unbind(Actor a){owners.remove(a.data.lease);policies.remove(a.data.lease);}
    private static void disconnect(Hub h,String id){
        if(id==null)return;
        for(var a:h.actors())if(Objects.equals(owners.get(a.data.lease),id)&&owners.containsKey(a.data.lease)){
            String policy=policies.get(a.data.lease);unbind(a);
            h.actions.removeIf(q->q.actorId().equals(a.data.actor_id));a.data.lease="";
            a.data.controller="BUILTIN";
            if(policy.equals("FROZEN"))h.ticks.requestFreeze();
            h.event("control_disconnected",Map.of("actor_id",a.data.actor_id,"policy",policy,"state",ActorSnapshot.get(a)));
        }
    }
}
