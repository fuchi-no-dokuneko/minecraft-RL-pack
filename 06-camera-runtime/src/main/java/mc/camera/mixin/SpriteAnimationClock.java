package mc.camera.mixin;

import mc.camera.SpriteClock;
import net.minecraft.client.texture.SpriteContents;
import org.spongepowered.asm.mixin.*;
import org.spongepowered.asm.mixin.injection.*;
import org.spongepowered.asm.mixin.injection.callback.CallbackInfo;

@Mixin(SpriteContents.AnimatorImpl.class)
public abstract class SpriteAnimationClock {
    @Shadow int frame;
    @Shadow int currentTime;
    @Shadow @Final SpriteContents.Animation animation;
    @Shadow @Final private SpriteContents.Interpolation interpolation;
    @Unique private long mcPeriod,mcTick=Long.MIN_VALUE;

    @Inject(method="tick",at=@At("HEAD"),cancellable=true)
    private void simulationTick(int x,int y,CallbackInfo ci) {
        Long tick=SpriteClock.tick;
        if(tick==null){mcTick=Long.MIN_VALUE;return;}
        ci.cancel();if(mcTick==tick)return;
        if(mcPeriod==0)for(var f:animation.frames)mcPeriod+=f.time;
        long offset=Math.floorMod(tick,mcPeriod);frame=0;
        while(offset>=animation.frames.get(frame).time)offset-=animation.frames.get(frame++).time;
        currentTime=(int)offset;
        animation.upload(x,y,animation.frames.get(frame).index);
        if(interpolation!=null&&currentTime>0)
            interpolation.apply(x,y,(SpriteContents.AnimatorImpl)(Object)this);
        mcTick=tick;
    }
}
