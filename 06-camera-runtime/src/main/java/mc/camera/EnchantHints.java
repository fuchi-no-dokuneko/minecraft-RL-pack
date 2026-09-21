package mc.camera;

import com.google.gson.JsonObject;
import net.minecraft.text.Text;
import java.util.*;

public final class EnchantHints {
    public static List<Text> read(JsonObject row) {
        var lines=new ArrayList<Text>();lines.add(EnchantDrawing.label(row));
        int required=row.get("required_level").getAsInt(),cost=row.get("level_cost").getAsInt();
        if(required>0) {
            lines.add(Text.literal("Requires level "+required));
            lines.add(Text.literal("Cost: "+cost+(cost==1?" level + ":" levels + ")+cost+" lapis"));
        }
        if(!row.get("available").getAsBoolean())lines.add(Text.literal(switch(row.get("reason").getAsString()) {
            case "INSUFFICIENT_RESOURCE" -> "More levels or lapis needed.";
            case "OUT_OF_RANGE" -> "Move closer to the table.";
            default -> "Insert an unenchanted item.";
        }));
        return lines;
    }
}
