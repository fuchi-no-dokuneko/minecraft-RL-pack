package lab.minecraft.client;

import java.nio.*;
import java.nio.channels.FileChannel;
import java.nio.file.*;
import net.minecraft.client.gl.Framebuffer;

public final class CraftCapture {
    private static boolean loaded;
    private static native ByteBuffer rgb(int framebuffer,int width,int height);
    public static long write(Framebuffer frame,Path output)throws Exception{
        long start=System.nanoTime();
        if(!loaded){System.load(System.getProperty("rl.native"));loaded=true;}
        ByteBuffer pixels=rgb(frame.fbo,frame.textureWidth,frame.textureHeight);
        if(pixels==null)throw new IllegalArgumentException("INVALID_FRAMEBUFFER_SIZE");
        try(var channel=FileChannel.open(output,StandardOpenOption.CREATE,
            StandardOpenOption.READ,StandardOpenOption.WRITE,StandardOpenOption.TRUNCATE_EXISTING)){
            var target=channel.map(FileChannel.MapMode.READ_WRITE,0,128*128*3);
            for(int y=0;y<128;y++)for(int x=0;x<128;x++){
                int offset=((frame.textureHeight-1-y*frame.textureHeight/128)*frame.textureWidth+x*frame.textureWidth/128)*3;
                for(int c=0;c<3;c++)target.put(pixels.get(offset+c));
            }
            target.force();
        }
        return System.nanoTime()-start;
    }
}
