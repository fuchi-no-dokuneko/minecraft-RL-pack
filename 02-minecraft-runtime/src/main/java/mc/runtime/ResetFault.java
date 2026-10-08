package mc.runtime;

import com.google.gson.JsonObject;

/** A partially applied Reset cannot serve observations or accept mutations. */
final class ResetFault {
    static void quarantine(Core c,RuntimeException error) {
        WorldFault.quarantine(c,"RESET_FAILED",error);
    }
    static JsonObject result(Core c,String code) {
        return WorldFault.result(c,code);
    }
}
