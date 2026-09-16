package mc.camera.mixin;

import mc.camera.*;
import net.minecraft.client.MinecraftClient;
import net.minecraft.client.gui.screen.Screen;
import net.minecraft.client.gui.screen.ingame.InventoryScreen;
import org.spongepowered.asm.mixin.Mixin;
import org.spongepowered.asm.mixin.injection.*;

@Mixin(MinecraftClient.class)
public abstract class ActorInventoryScreen {
    @ModifyVariable(method="setScreen",at=@At("HEAD"),argsOnly=true)
    private Screen actorInventory(Screen screen) {
        if(screen instanceof InventoryScreen&&InputChannel.active()) {
            var actor=InputChannel.actor();
            return actor!=null&&actor.get("species").getAsString().equals("human_r")?new ActorInventory():new ControlScreen();
        }
        return screen;
    }
}
