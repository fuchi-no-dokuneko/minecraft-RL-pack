package mc.content;

import net.fabricmc.api.ModInitializer;
import net.minecraft.item.Item;
import net.minecraft.registry.*;
import net.minecraft.util.Identifier;

public final class Content implements ModInitializer {
    public static Item TNT_CANNON;
    public void onInitialize() {
        TNT_CANNON=Registry.register(Registries.ITEM,Identifier.of("mc","tnt_cannon"),
            new Item(new Item.Settings().maxCount(1)));
    }
}
