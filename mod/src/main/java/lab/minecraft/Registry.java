package lab.minecraft;

import net.fabricmc.fabric.api.object.builder.v1.entity.FabricDefaultAttributeRegistry;
import net.minecraft.entity.*;
import net.minecraft.item.*;
import net.minecraft.registry.Registries;
import net.minecraft.util.Identifier;

public final class Registry {
    public static EntityType<Actor> ACTOR;
    public static EntityType<Bullet> BULLET;
    public static Item GUN, AMMO, ARMOR, REGULATOR;
    public static TurretBlock TURRET;
    public static net.minecraft.block.entity.BlockEntityType<Turret> TURRET_TYPE;
    public static Identifier id(String name){return Identifier.of("minecraft_rl",name);}
    public static void init(){
        ACTOR=net.minecraft.registry.Registry.register(Registries.ENTITY_TYPE,id("actor"),
            EntityType.Builder.create(Actor::new,SpawnGroup.CREATURE).dimensions(.6f,1.8f).build("minecraft_rl:actor"));
        FabricDefaultAttributeRegistry.register(ACTOR,Actor.attributes());
        BULLET=net.minecraft.registry.Registry.register(Registries.ENTITY_TYPE,id("bullet"),
            EntityType.Builder.<Bullet>create(Bullet::new,SpawnGroup.MISC).dimensions(.15f,.15f).build("minecraft_rl:bullet"));
        GUN=item("gun",new Item(new Item.Settings().maxDamage(100)));
        AMMO=item("ammo",new Item(new Item.Settings()));
        ARMOR=item("vest",new ArmorItem(ArmorMaterials.LEATHER,ArmorItem.Type.CHESTPLATE,new Item.Settings().maxDamage(100)));
        REGULATOR=item("regulator",new Item(new Item.Settings().maxCount(1)));
        TURRET=net.minecraft.registry.Registry.register(Registries.BLOCK,id("turret"),new TurretBlock(net.minecraft.block.AbstractBlock.Settings.create().strength(2)));
        TURRET_TYPE=net.minecraft.registry.Registry.register(Registries.BLOCK_ENTITY_TYPE,id("turret"),
            net.fabricmc.fabric.api.object.builder.v1.block.entity.FabricBlockEntityTypeBuilder.create(Turret::new,TURRET).build());
        item("turret",new BlockItem(TURRET,new Item.Settings()));
    }
    private static Item item(String name,Item item){
        return net.minecraft.registry.Registry.register(Registries.ITEM,id(name),item);
    }
}
