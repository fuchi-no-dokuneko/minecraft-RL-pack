package mc.runtime;

import net.minecraft.entity.Entity;
import net.minecraft.world.World;
import net.minecraft.world.explosion.*;

public final class TntExplosion {
    public static void explode(TntShot shot) {
        var c=shot.core;var w=shot.getWorld();
        var behavior=new ExplosionBehavior() {
            @Override public float calculateDamage(Explosion explosion,Entity target) {
                return (float)(super.calculateDamage(explosion,target)*c.rules.number("tnt_damage_scale"));
            }
        };
        w.createExplosion(shot,w.getDamageSources().explosion(shot,shot.getOwner()),behavior,shot.getPos(),
            (float)c.rules.number("tnt_power"),false,
            c.rules.flag("tnt_break_blocks")?World.ExplosionSourceType.TNT:World.ExplosionSourceType.NONE);
    }
}
