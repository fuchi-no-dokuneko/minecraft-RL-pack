package mc.runtime;

import com.google.gson.JsonObject;

public final class PlayerItems {
    public static void validate(ActorState a,JsonObject args) {
        if(!a.species.equals("human_r"))throw new IllegalArgumentException("ACTOR_KIND_UNSUPPORTED");
        var p=(HumanPlayer)a.entity;
        var hand=PlayerHand.read(args);
        if(args.has("sync_id"))integer(args,"sync_id",0,Integer.MAX_VALUE);
        if(args.has("sync_id")&&args.get("sync_id").getAsInt()!=p.currentScreenHandler.syncId)
            throw new IllegalArgumentException("STALE_SCREEN");
        switch(args.get("operation_id").getAsString()) {
            case "interact_entity","attack_entity","dismount" -> PlayerEntities.validate(p,args);
            case "fill_recipe" -> PlayerRecipes.validate(p,args);
            case "screen_button","wake_up","select_trade","start_gliding" -> PlayerOperations.validate(p,args);
            case "respawn" -> {if(p.isAlive())throw new IllegalArgumentException("ACTOR_ALIVE");}
            case "select_slot" -> integer(args,"slot",0,8);
            case "drop" -> {if(args.has("all")&&!args.getAsJsonPrimitive("all").isBoolean())bad();}
            case "use_item" -> ItemUse.validate(RuntimeMod.active,a,hand);
            case "close_container","stop_use" -> {}
            case "interact_block","break_start","break_stop","break_abort" -> InteractionTarget.hit(p,args);
            case "slot_click" -> PlayerSlots.validate(p,args);
            default -> throw new IllegalArgumentException("ACTION_UNSUPPORTED");
        }
    }
    static void integer(JsonObject args,String key,int min,int max) {
        double n=args.get(key).getAsDouble();if(!Double.isFinite(n)||n%1!=0||n<min||n>max)bad();
    }
    static void bad(){throw new IllegalArgumentException("CONFIG_INVALID");}
    public static void run(Core c,ActorState a,JsonObject args) {
        var p=(HumanPlayer)a.entity;String op=args.get("operation_id").getAsString();String result="SUCCESS";
        switch(op) {
            case "interact_entity","attack_entity","dismount" -> result=PlayerEntities.run(p,args);
            case "fill_recipe" -> PlayerRecipes.fill(p,args);
            case "screen_button","wake_up","select_trade","start_gliding" -> result=PlayerOperations.run(p,args);
            case "respawn" -> HumanLife.respawn(c,a);
            case "select_slot" -> p.getInventory().selectedSlot=args.get("slot").getAsInt();
            case "drop" -> p.dropSelectedItem(args.has("all")&&args.get("all").getAsBoolean());
            case "stop_use" -> p.stopUsingItem();
            case "close_container" -> p.closeHandledScreen();
            case "slot_click" -> PlayerSlots.click(p,args);
            case "use_item" -> result=ItemUse.run(c,a,PlayerHand.read(args));
            default -> result=PlayerBlocks.run(p,op,args);
        }
        c.events.emit("PLAYER_INTERACT",Events.fields("actor_uuid",a.id,"request_id",a.skills.requestId,"operation_id",op,"result",result));
    }
}
