package mc.probe;

import java.util.*;
import net.fabricmc.loader.api.FabricLoader;
import org.objectweb.asm.tree.ClassNode;
import org.spongepowered.asm.mixin.extensibility.*;

/** Runtime-specific fixtures are absent from the mod-free redstone reference. */
public final class ProbeMixins implements IMixinConfigPlugin {
    public void onLoad(String mixinPackage) {}
    public String getRefMapperConfig(){return null;}
    public boolean shouldApplyMixin(String target,String mixin) {
        String name=mixin.substring(mixin.lastIndexOf('.')+1);
        return !Set.of("ReferenceProjectileRandom","HumanProbeInput","PlayerReferenceDecision","ResetWriteFailure","EventWriteFailure","RegistrationMismatch").contains(name)
            ||FabricLoader.getInstance().isModLoaded("mc_runtime");
    }
    public void acceptTargets(Set<String> mine,Set<String> others) {}
    public List<String> getMixins(){return null;}
    public void preApply(String target,ClassNode node,String mixin,IMixinInfo info) {}
    public void postApply(String target,ClassNode node,String mixin,IMixinInfo info) {}
}
