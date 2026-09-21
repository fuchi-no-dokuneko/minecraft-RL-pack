package mc.runtime.mixin;

import mc.runtime.FireEvidence;
import com.google.gson.*;
import net.minecraft.entity.Entity;
import net.minecraft.nbt.NbtCompound;
import org.spongepowered.asm.mixin.*;
import org.spongepowered.asm.mixin.injection.*;
import org.spongepowered.asm.mixin.injection.callback.*;

@Mixin(Entity.class)
public abstract class BurnEvidence implements FireEvidence {
    @Unique private JsonObject mc$fire;
    public JsonObject mc$fireOrigin(){return mc$fire;}
    public void mc$fireOrigin(JsonObject value){mc$fire=value;}
    @Inject(method="setFireTicks",at=@At("HEAD"))
    private void change(int ticks,CallbackInfo ci) {
        if(ticks<=0||ticks>((Entity)(Object)this).getFireTicks())mc$fire=null;
    }
    @Inject(method="writeNbt",at=@At("RETURN"))
    private void save(NbtCompound n,CallbackInfoReturnable<NbtCompound> ci) {
        if(mc$fire!=null)n.putString("mc_fire_evidence",mc$fire.toString());
    }
    @Inject(method="readNbt",at=@At("TAIL"))
    private void load(NbtCompound n,CallbackInfo ci) {
        mc$fire=n.contains("mc_fire_evidence")?JsonParser.parseString(n.getString("mc_fire_evidence")).getAsJsonObject():null;
    }
}
