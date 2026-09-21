package mc.camera;

import com.google.gson.JsonObject;
import net.minecraft.client.texture.NativeImage;
import net.minecraft.util.math.ColorHelper;
import java.nio.file.*;
import java.io.IOException;

public final class FramePixels {
    private static boolean referenced;
    public static JsonObject write(NativeImage image,Path folder,String id) throws IOException {
        long started=System.nanoTime();byte[] pixels=new byte[256*256*3];int i=0;
        for(int y=0;y<256;y++)for(int x=0;x<256;x++) {
            int color=image.getColor(x,y);
            pixels[i++]=(byte)ColorHelper.Abgr.getRed(color);
            pixels[i++]=(byte)ColorHelper.Abgr.getGreen(color);
            pixels[i++]=(byte)ColorHelper.Abgr.getBlue(color);
        }
        long packed=System.nanoTime();Files.createDirectories(folder);
        Files.write(folder.resolve(id+".rgb"),pixels);
        boolean reference=!referenced;
        if(reference){image.writeTo(folder.resolve(id+".png"));referenced=true;}
        var timing=new JsonObject();timing.addProperty("pixel_pack_ns",packed-started);
        timing.addProperty("pixel_write_ns",System.nanoTime()-packed);
        timing.addProperty("pixel_reference",reference);return timing;
    }
}
