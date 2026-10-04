package mc.camera;

import com.google.gson.*;
import net.minecraft.client.MinecraftClient;
import org.lwjgl.glfw.GLFW;

public final class ControlOperations {
    static final boolean[] held=new boolean[350];
    public static int potion;
    static boolean edge(long window,int key) {
        boolean now=GLFW.glfwGetKey(window,key)==GLFW.GLFW_PRESS,old=held[key];held[key]=now;return now&&!old;
    }
    static boolean mouse(long window,int button) {
        int slot=330+button;boolean now=GLFW.glfwGetMouseButton(window,button)==GLFW.GLFW_PRESS,old=held[slot];held[slot]=now;return now&&!old;
    }
    public static JsonObject sample(MinecraftClient c) {
        long win=c.getWindow().getHandle();var a=InputChannel.actor();if(a==null)return null;
        boolean witch=a.get("species").getAsString().equals("witch_r");JsonObject result=null;
        if(edge(win,GLFW.GLFW_KEY_SPACE)&&!witch) {
            var body=a.getAsJsonObject("body");
            if(body.has("can_glide")&&body.get("can_glide").getAsBoolean())result=ControlAim.player("start_gliding");
        }
        if(edge(win,GLFW.GLFW_KEY_LEFT_SHIFT)&&!witch) {
            var body=a.getAsJsonObject("body");
            if(body.has("sleep")&&body.getAsJsonObject("sleep").get("sleeping").getAsBoolean())result=ControlAim.player("wake_up");
            else if(a.has("vehicle_uuid")&&!a.get("vehicle_uuid").isJsonNull())result=ControlAim.player("dismount");
        }
        for(int i=0;i<9;i++)if(edge(win,GLFW.GLFW_KEY_1+i)) {
            if(witch){if(i<3)potion=i;}
            else{result=ControlAim.player("select_slot");result.getAsJsonObject("args").addProperty("slot",i);}
        }
        if(edge(win,GLFW.GLFW_KEY_Q)&&!witch)result=ControlAim.player("drop");
        if(edge(win,GLFW.GLFW_KEY_R)) {
            var args=new JsonObject();args.addProperty("ability_id","minecraft:healing");
            result=witch?ControlAim.operation("use_self_ability",args):ControlAim.player("respawn");
        }
        boolean left=mouse(win,0),right=mouse(win,1);
        if(witch&&right) {
            var d=ControlAim.direction(c);var v=new JsonObject();v.addProperty("x",d.x);v.addProperty("y",d.y);v.addProperty("z",d.z);
            var args=new JsonObject();args.addProperty("potion_kind",new String[]{"COMMAND","REVIVE","SUMMON"}[potion]);args.add("launch_direction",v);
            result=ControlAim.operation("cast_potion",args);
        }else if(!witch&&(left||right))result=ControlAim.click(c,right);
        if(right&&!witch&&result!=null&&GLFW.glfwGetKey(win,GLFW.GLFW_KEY_LEFT_ALT)==GLFW.GLFW_PRESS)
            result.getAsJsonObject("args").addProperty("hand","OFF_HAND");
        return result;
    }
}
