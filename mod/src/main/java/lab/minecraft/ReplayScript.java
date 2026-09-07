package lab.minecraft;

import com.google.gson.*;
import lab.minecraft.rpc.Wire;
import net.minecraft.util.math.BlockPos;
import net.minecraft.block.LeverBlock;
import java.util.*;

public final class ReplayScript {
    private static JsonArray entries=new JsonArray();
    private static long start,end;
    private static boolean active;
    public static void reset(){active=false;entries=new JsonArray();}
    public static Object begin(Hub h,JsonObject q){
        entries=q.getAsJsonArray("entries").deepCopy();start=h.tick();end=start+Json.num(q,"ticks",60);active=true;
        if(entries.size()>1000||end-start<1||end-start>2000)throw new IllegalArgumentException("INVALID_SCRIPT");
        return Map.of("start_tick",start,"end_tick",end,"entries",entries.size());
    }
    public static void before(Hub h){
        if(!active)return;
        for(var value:entries){var q=value.getAsJsonObject();if(q.get("at").getAsLong()!=h.tick()-start)continue;
            try{
                String kind=Json.str(q,"kind","");
                if(kind.equals("lever")){
                    var p=new BlockPos(Json.num(q,"x",-6),-60,Json.num(q,"z",10));var state=h.world().getBlockState(p);
                    h.world().setBlockState(p,state.with(LeverBlock.POWERED,q.get("powered").getAsBoolean()),3);
                    h.world().updateNeighbors(p,state.getBlock());h.world().updateNeighbors(p.down(),state.getBlock());
                }else if(kind.equals("probe")){q.addProperty("op","moving_probe");WorldFixtures.call(h,q);
                }else if(kind.equals("damage")){
                    var a=h.actor(Json.str(q,"actor_id","monster"));a.timeUntilRegen=0;a.damage(h.world().getDamageSources().generic(),q.get("amount").getAsFloat());
                }else{
                    var a=h.actor(Json.str(q,"actor_id","human"));
                    var action=Wire.ActorAction.newBuilder().setActorId(a.data.actor_id).setLease(a.data.lease)
                        .setSequence(a.data.sequence+1).setKind(kind).setDx(number(q,"dx")).setDz(number(q,"dz"))
                        .setYaw(number(q,"yaw")).setTargetId(Json.str(q,"target_id","")).setAbility(Json.str(q,"ability",""));
                    Actions.submit(h,Wire.Request.newBuilder().setRequestId("script-"+h.tick()+"-"+a.data.actor_id)
                        .setEpisodeId(h.episode).setExpectedTick(h.tick()).setAction(action).build());
                }
            }catch(Exception e){h.event("script_rejected",Map.of("input",q,"reason",e.toString()));}
        }
    }
    private static double number(JsonObject q,String key){return q.has(key)?q.get(key).getAsDouble():0;}
    public static void after(Hub h){if(active&&h.tick()>=end){active=false;if(h.ticks.mode.equals("PLAY"))h.ticks.mode("FROZEN");}}
}
