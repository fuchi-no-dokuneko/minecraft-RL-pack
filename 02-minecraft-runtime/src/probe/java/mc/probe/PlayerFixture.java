package mc.probe;

import mc.runtime.*;
import net.minecraft.server.network.ServerPlayerEntity;
import net.minecraft.block.Blocks;
import net.minecraft.util.math.BlockPos;
import net.minecraft.world.GameMode;
import java.util.*;

public final class PlayerFixture {
    static final String[] cases={"walk","jump","sprint","sneak","wall","fall","shield"};
    static final int ticks=35;
    static ActorState actor;
    static String kind;
    static ServerPlayerEntity client(Core c) {
        return c.server.getPlayerManager().getPlayer("VanillaReference");
    }
    static com.google.gson.JsonObject setup(Core c,int index,int phase) {
        kind=cases[index];var reference=client(c);reference.changeGameMode(GameMode.SPECTATOR);
        reference.networkHandler.requestTeleport(14,90,14,0,0);
        var actors=List.of(Map.of("key","motion","species",phase==1?"human_r":"human_s",
            "x",phase==0?14:-12.5,"z",phase==0?14:-12.5));
        Reset.apply(c,Events.fields("scene","gameplay","seed",11,"actors",actors));
        var blocks=PlayerArena.prepare(c,kind);
        double y=kind.equals("fall")?69:64;
        ServerPlayerEntity p=reference;
        actor=phase==0?null:c.actors.all.values().iterator().next();
        if(actor!=null)p=(HumanPlayer)actor.entity;
        p.changeGameMode(GameMode.SURVIVAL);p.stopUsingItem();p.getInventory().clear();p.setHealth(20);
        p.setSprinting(false);p.setSneaking(false);p.setJumping(false);
        p.setPose(net.minecraft.entity.EntityPose.STANDING);
        if(kind.equals("shield")) {
            p.setStackInHand(net.minecraft.util.Hand.MAIN_HAND,net.minecraft.item.Items.SHIELD.getDefaultStack());
            p.setCurrentHand(net.minecraft.util.Hand.MAIN_HAND);
        }
        p.getHungerManager().setFoodLevel(20);p.getHungerManager().setSaturationLevel(5);
        p.networkHandler.requestTeleport(-12.5,y,-12.5,-90,0);p.setVelocity(0,0,0);
        p.setOnGround(!kind.equals("fall"));p.fallDistance=0;
        return Events.fields("id",UUID.randomUUID().toString(),"case",kind,"ticks",ticks,"x",-12.5,"y",y,"blocks",blocks);
    }
    public static void input(HumanPlayer p) {
        if(actor==null||p!=actor.entity)return;
        actor.dx=kind.equals("fall")?0:1;actor.dz=0;actor.jump=kind.equals("jump");
        actor.sprint=kind.equals("sprint");actor.sneak=kind.equals("sneak");RuntimeMod.active.actors.input(actor);
    }
    static void write(java.nio.file.Path path,com.google.gson.JsonObject command) throws Exception {
        var temp=path.resolve("command.tmp");java.nio.file.Files.writeString(temp,command.toString());
        java.nio.file.Files.move(temp,path.resolve("command.json"),java.nio.file.StandardCopyOption.REPLACE_EXISTING,java.nio.file.StandardCopyOption.ATOMIC_MOVE);
    }
}
