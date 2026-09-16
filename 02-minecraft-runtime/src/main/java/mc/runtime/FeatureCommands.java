package mc.runtime;

import com.google.gson.JsonObject;

public final class FeatureCommands {
    public static JsonObject apply(Core c,String operation,JsonObject args) {
        if(operation.equals("SetCamera"))return c.cameras.configure(args);
        if(operation.equals("GetCameras"))return c.cameras.read();
        if(operation.equals("SetFeature")) {
            if(!args.get("feature_id").getAsString().equals("shared_storage"))throw new IllegalArgumentException("FEATURE_UNSUPPORTED");
            var change=new JsonObject();change.add("shared_storage_enabled",args.get("enabled"));args=change;
        }
        ModeConfig.apply(c,args);var result=c.commands.ok();
        result.addProperty("applied_tick",c.clock.tick);return result;
    }
}
