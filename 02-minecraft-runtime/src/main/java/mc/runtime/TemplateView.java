package mc.runtime;

import com.google.gson.*;

public final class TemplateView {
    public static JsonObject read(Core c) {
        var j=c.rules.data.getAsJsonObject("castle_template");var o=WorldSettings.origin(c.rules);
        var blocks=TemplatePlacement.blocks(c.rules);
        var bounds=Events.fields("dimension_id",Dimensions.OVERWORLD);
        String[] axes={"x","y","z"};
        for(int i=0;i<3;i++) {
            final int axis=i;
            var values=blocks.stream().mapToInt(p->axis==0?p.getX():axis==1?p.getY():p.getZ()).summaryStatistics();
            bounds.addProperty(axes[i]+"min",values.getMin());bounds.addProperty(axes[i]+"max",values.getMax()+1);
        }
        var result=Events.fields("template_id",j.get("template_id"),"placement_origin",j.get("placement_origin"),
            "ground_y",o.getY(),"world_bounds",bounds,"structure_count",blocks.size());
        for(String key:java.util.List.of("entrance","center")) {
            double[] p={o.getX()+.5,o.getY(),o.getZ()+(key.equals("entrance")?-5.5:.5)};
            if(j.has(key)){var v=WorldSettings.vector(j.getAsJsonArray(key));p=new double[]{o.getX()+v.getX()+.5,o.getY()+v.getY(),o.getZ()+v.getZ()+.5};}
            result.add(key,Events.fields("value",p).get("value"));
        }
        return result;
    }
}
