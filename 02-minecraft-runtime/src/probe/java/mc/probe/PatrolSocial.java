package mc.probe;

import mc.runtime.*;
import java.util.*;

final class PatrolSocial {
    static void cycle() {
        var g=PatrolSocialFixture.guard;
        g.patrol.target=PatrolTargets.select(g);PatrolSocialFixture.reference.select();
    }
    static boolean run(Core c,List<Object> rows) {
        boolean pass=true;
        try {
            for(String name:List.of("reputation_safe","reputation_hostile","angry","universal","expired","forgive")) {
                PatrolSocialFixture.setup(c,name);
                if(name.equals("expired")) {
                    for(int i=0;i<10;i++)cycle();
                    PatrolSocialFixture.enemy.refreshPositionAndAngles(-.5,64,-12.5,0,0);
                }
                for(int i=0;i<100;i++)cycle();
                var g=PatrolSocialFixture.guard;var r=PatrolSocialFixture.reference;var p=PatrolSocialFixture.enemy;
                boolean expected=!Set.of("reputation_safe","expired").contains(name);
                boolean equal=g.patrol.target==r.getTarget()&&(g.patrol.target==p)==expected;
                if(name.equals("forgive")) {
                    p.damage(p.getWorld().getDamageSources().genericKill(),Float.MAX_VALUE);r.forgive(p);cycle();
                    equal&=g.patrol.target==null&&r.getTarget()==null&&g.patrol.angerTicks==0&&r.getAngerTime()==0;
                }
                pass&=equal;
                rows.add(Events.fields("case",name,"equal",equal,"actual",g.patrol.target==null?null:g.patrol.target.getUuidAsString(),
                    "expected",r.getTarget()==null?null:r.getTarget().getUuidAsString(),"anger_ticks",g.patrol.angerTicks,
                    "reference_anger_ticks",r.getAngerTime(),"reputation",PatrolSocialFixture.villager==null?null:
                        PatrolSocialFixture.villager.getReputation(p),"guard",g.id));
                PatrolSocialFixture.clear(c);
            }
            return pass;
        }finally{PatrolSocialFixture.clear(c);}
    }
}
