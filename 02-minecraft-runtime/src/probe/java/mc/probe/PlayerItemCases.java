package mc.probe;

import mc.runtime.*;
import net.minecraft.server.network.ServerPlayerEntity;
import net.minecraft.item.*;
import net.minecraft.screen.slot.SlotActionType;
import java.util.function.Consumer;

final class PlayerItemCases {
    static void click(ServerPlayerEntity p,int slot,int button,SlotActionType type) {
        var c=RuntimeMod.active;var actor=c.actors.find(p);
        if(actor==null)p.currentScreenHandler.onSlotClick(slot,button,type,p);
        else PlayerItems.run(c,actor,Events.fields("operation_id","slot_click","slot",slot,"button",button,"slot_action",type.toString()));
    }
    static void close(ServerPlayerEntity p) {
        var c=RuntimeMod.active;var actor=c.actors.find(p);
        if(actor==null)p.closeHandledScreen();else PlayerItems.run(c,actor,Events.fields("operation_id","close_container"));
    }
    static void run(PlayerItemsProbe probe) {
        probe.check("survival_template",p->{});
        probe.check("crafting_inputs",p->{
            p.getInventory().setStack(0,new ItemStack(Items.OAK_PLANKS,4));
            click(p,36,0,SlotActionType.PICKUP);
            for(int slot=1;slot<=4;slot++)click(p,slot,1,SlotActionType.PICKUP);
        });
        probe.check("crafting_result",p->click(p,0,0,SlotActionType.QUICK_MOVE));
        probe.check("equipment_damage",p->{
            var armor=Items.IRON_CHESTPLATE.getDefaultStack();armor.setDamage(7);
            p.getInventory().setStack(1,armor);click(p,37,0,SlotActionType.QUICK_MOVE);
        });
        probe.check("unequip",p->click(p,6,0,SlotActionType.QUICK_MOVE));
        probe.check("container_transfer",p->{
            var chest=new net.minecraft.inventory.SimpleInventory(27);
            chest.setStack(0,new ItemStack(Items.DIAMOND,5));
            p.openHandledScreen(new net.minecraft.screen.SimpleNamedScreenHandlerFactory(
                (id,inventory,player)->net.minecraft.screen.GenericContainerScreenHandler.createGeneric9x3(id,inventory,chest),net.minecraft.text.Text.literal("Reference")));
            click(p,0,0,SlotActionType.QUICK_MOVE);
        });
        probe.check("close_container",PlayerItemCases::close);
        probe.check("drop",p->{
            p.getInventory().selectedSlot=0;p.getInventory().setStack(0,new ItemStack(Items.COBBLESTONE,2));
            var c=RuntimeMod.active;var actor=c.actors.find(p);
            if(actor==null)p.dropSelectedItem(false);else PlayerItems.run(c,actor,Events.fields("operation_id","drop","all",false));
        });
    }
}
