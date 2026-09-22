package mc.probe;

import mc.runtime.*;
import net.minecraft.entity.SpawnReason;
import net.minecraft.item.*;
import net.minecraft.util.math.Vec3d;
import net.minecraft.world.TeleportTarget;
import java.util.*;

final class DimensionReloadFixture {
    static void create(Core c) {
        PotionDimensionsFixture.start(c,"REVIVE",1);
        String id=UUID.nameUUIDFromBytes("dimension_reload:human".getBytes()).toString();
        var a=ActorFactory.create(c,id,"human_r",12.5,12.5);c.actors.all.put(id,a);a.source="EXTERNAL_WAIT";
        var p=(HumanPlayer)a.entity;
        p.teleportTo(new TeleportTarget(PotionDimensionsFixture.nether,new Vec3d(12.5,70,12.5),Vec3d.ZERO,180,0,TeleportTarget.NO_OP));
        p.getInventory().setStack(4,new ItemStack(Items.DIAMOND,17));
    }
    static Object state(Core c) {
        var actors=new ArrayList<Object>();
        for(var a:c.actors.all.values()) {
            var e=a.entity;
            actors.add(Events.fields("actor",a.id,"entity",e.getUuidAsString(),"species",a.species,"life",a.life,
                "dimension",e.getWorld().getRegistryKey().getValue().toString(),"position",List.of(e.getX(),e.getY(),e.getZ()),
                "health",e.getHealth(),"skills",a.skills.json(),"inventory",e instanceof HumanPlayer p?
                    p.getInventory().getStack(4).getCount():0));
        }
        var potions=new ArrayList<Object>();
        c.server.getWorlds().forEach(w->w.iterateEntities().forEach(e->{if(e instanceof TrainingPotion)
            potions.add(Events.fields("entity",e.getUuidAsString(),"dimension",w.getRegistryKey().getValue().toString(),
                "position",List.of(e.getX(),e.getY(),e.getZ()),"velocity",List.of(e.getVelocity().x,e.getVelocity().y,e.getVelocity().z)));}));
        return Map.of("actors",actors,"potions",potions,"tick",c.clock.tick,"episode_id",c.episode);
    }
}
