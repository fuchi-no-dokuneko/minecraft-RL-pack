package mc.probe;

import mc.runtime.*;
import com.google.gson.JsonParser;
import com.mojang.authlib.GameProfile;
import net.minecraft.server.network.*;
import net.minecraft.network.packet.c2s.common.SyncedClientOptions;
import net.minecraft.world.GameMode;
import net.minecraft.util.Hand;
import net.minecraft.item.Items;
import java.util.*;

public final class HungerFixture {
    static final String[] names={"saturated_regeneration","slow_regeneration","starvation","eating","sprint_travel_stats"};
    static final int[] ticks={120,240,240,80,400};
    static ServerPlayerEntity reference;
    static List<ServerPlayerEntity> players;
    static void reset(Core c,int index) {
        if(reference!=null)c.server.getPlayerManager().remove(reference);
        Reset.apply(c,JsonParser.parseString("{\"scene\":\"gameplay\",\"actors\":[{\"key\":\"r\",\"species\":\"human_r\",\"x\":-6,\"z\":-12},{\"key\":\"s\",\"species\":\"human_s\",\"x\":0,\"z\":-12}]}").getAsJsonObject());
        c.server.setDifficulty(net.minecraft.world.Difficulty.HARD,true);
        var profile=new GameProfile(UUID.randomUUID(),"HungerReference");
        reference=new ServerPlayerEntity(c.server,c.server.getOverworld(),profile,SyncedClientOptions.createDefault());
        c.server.getPlayerManager().onPlayerConnect(new LocalConnection(),reference,ConnectedClientData.createDefault(profile,false));
        reference.changeGameMode(GameMode.SURVIVAL);reference.refreshPositionAndAngles(6,64,-12,0,0);
        players=new ArrayList<>();players.add(reference);
        c.actors.all.values().forEach(a->players.add((HumanPlayer)a.entity));
        for(var p:players) {
            p.getInventory().clear();p.setHealth(index<2?10:20);p.setOnGround(true);
            ((mc.runtime.mixin.PlayerCheckpoint)p).joinTicks(0);
            var h=p.getHungerManager();h.setFoodLevel(index==1?18:index==2?0:index==3?10:20);
            h.setSaturationLevel(index==0||index==4?5:0);h.setExhaustion(0);
            if(index==3)p.setStackInHand(Hand.MAIN_HAND,Items.APPLE.getDefaultStack());
        }
    }
    static void input(int index,int tick) {
        for(var p:players) {
            if(index==3&&tick==1)p.interactionManager.interactItem(p,p.getServerWorld(),p.getMainHandStack(),Hand.MAIN_HAND);
            if(index==4){p.setOnGround(true);p.setSprinting(true);p.increaseTravelMotionStats(.28,0,0);}
        }
        reference.playerTick();
    }
}
