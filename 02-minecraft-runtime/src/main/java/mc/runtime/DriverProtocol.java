package mc.runtime;

import com.google.gson.*;
import java.io.*;
import java.nio.charset.StandardCharsets;

/** Embed the exact shared contract manifest at build time. */
public final class DriverProtocol {
    private static final JsonObject CONTRACT=load();
    private static JsonObject load() {
        try(var stream=DriverProtocol.class.getResourceAsStream("/mc-protocol.json")) {
            if(stream==null)throw new IllegalStateException("PROTOCOL_MANIFEST_MISSING");
            return JsonParser.parseReader(new InputStreamReader(stream,StandardCharsets.UTF_8)).getAsJsonObject();
        }catch(IOException error){throw new UncheckedIOException(error);}
    }
    public static JsonObject registration(Core core) {
        var state=core.snapshot();state.add("contract",CONTRACT.deepCopy());return state;
    }
}
