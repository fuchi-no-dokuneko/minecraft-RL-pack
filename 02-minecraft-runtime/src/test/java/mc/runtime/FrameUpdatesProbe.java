package mc.runtime;

import org.junit.jupiter.api.Test;
import static org.junit.jupiter.api.Assertions.*;

class FrameUpdatesProbe {
    @Test void independentConsumersAndEpochs() {
        var updates=new FrameUpdates<Object>();var a=new Object();var b=new Object();
        String dimension="overworld",epoch="episode1:overworld";
        updates.sent(a,epoch,dimension,7);updates.sent(b,epoch,dimension,7);
        updates.changed(dimension,7);
        assertTrue(updates.needed(a,epoch,dimension,7));
        updates.sent(a,epoch,dimension,7);
        assertFalse(updates.needed(a,epoch,dimension,7));
        assertTrue(updates.needed(b,epoch,dimension,7));
        updates.sent(b,epoch,dimension,7);
        assertFalse(updates.needed(b,epoch,dimension,7));
        assertTrue(updates.needed(a,"episode2:overworld",dimension,7));
        assertTrue(updates.needed(a,epoch,dimension,8));
        updates.sent(a,epoch,dimension,8);
        assertFalse(updates.needed(a,epoch,dimension,8));
        updates.changed(dimension,7);updates.changed(dimension,7);
        assertTrue(updates.needed(a,epoch,dimension,7));
        assertTrue(updates.needed(b,epoch,dimension,7));
    }
}
