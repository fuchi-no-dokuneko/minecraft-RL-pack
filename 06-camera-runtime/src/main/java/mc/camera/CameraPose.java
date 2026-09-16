package mc.camera;

import com.google.gson.JsonObject;

public final class CameraPose {
    public static JsonObject from(JsonObject fence) {
        return fence.getAsJsonObject("camera_pose").deepCopy();
    }
}
