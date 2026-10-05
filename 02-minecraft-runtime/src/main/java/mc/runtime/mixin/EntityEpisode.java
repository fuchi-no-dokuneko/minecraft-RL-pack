package mc.runtime.mixin;

import mc.runtime.EpisodeEntity;
import net.minecraft.entity.Entity;
import net.minecraft.nbt.NbtCompound;
import org.spongepowered.asm.mixin.*;
import org.spongepowered.asm.mixin.injection.*;
import org.spongepowered.asm.mixin.injection.callback.*;

@Mixin(Entity.class)
public abstract class EntityEpisode implements EpisodeEntity {
    @Unique private String mc$episode="";
    @Unique private boolean mc$loaded;
    public String resetEpisode(){return mc$episode;}
    public void resetEpisode(String value){mc$episode=value;}
    public boolean loadedFromSave(){return mc$loaded;}
    @Inject(method="writeNbt",at=@At("RETURN"))
    private void save(NbtCompound tag,CallbackInfoReturnable<NbtCompound> ci) {
        if(!mc$episode.isEmpty())tag.putString("mc_episode",mc$episode);
    }
    @Inject(method="readNbt",at=@At("TAIL"))
    private void load(NbtCompound tag,CallbackInfo ci) {
        // Item entity_data also calls readNbt; only a saved episode is provenance.
        if(tag.contains("mc_episode",net.minecraft.nbt.NbtElement.STRING_TYPE)) {
            mc$episode=tag.getString("mc_episode");mc$loaded=true;
        }
    }
}
