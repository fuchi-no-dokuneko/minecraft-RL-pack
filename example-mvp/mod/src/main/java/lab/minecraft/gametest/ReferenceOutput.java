package lab.minecraft.gametest;

import lab.minecraft.Json;
import java.nio.file.*;

public final class ReferenceOutput {
    public static void save(String name,Object result){
        var path=Path.of(System.getProperty("rl.reference.output","reference.json.gz")).resolveSibling(name);
        try(var out=new java.util.zip.GZIPOutputStream(Files.newOutputStream(path))){
            out.write(Json.GSON.toJson(result).getBytes(java.nio.charset.StandardCharsets.UTF_8));
        }catch(Exception e){throw new RuntimeException(e);}
    }
}
