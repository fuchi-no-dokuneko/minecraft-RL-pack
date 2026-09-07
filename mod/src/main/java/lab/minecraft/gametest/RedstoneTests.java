package lab.minecraft.gametest;

import net.fabricmc.fabric.api.gametest.v1.FabricGameTest;
import net.minecraft.test.*;

public class RedstoneTests implements FabricGameTest {
    @GameTest(templateName=EMPTY_STRUCTURE,tickLimit=30)
    public void survivalReference(TestContext context){SurvivalReference.run(context);}
    @GameTest(templateName=EMPTY_STRUCTURE,tickLimit=100)
    public void independentTrace(TestContext context){ReferenceCase.run(context);}
    @GameTest(templateName=EMPTY_STRUCTURE,tickLimit=20)
    public void lamp(TestContext context){CircuitCase.run(context,0);}
    @GameTest(templateName=EMPTY_STRUCTURE,tickLimit=20)
    public void repeater(TestContext context){CircuitCase.run(context,1);}
    @GameTest(templateName=EMPTY_STRUCTURE,tickLimit=20)
    public void comparator(TestContext context){CircuitCase.run(context,2);}
    @GameTest(templateName=EMPTY_STRUCTURE,tickLimit=20)
    public void observer(TestContext context){CircuitCase.run(context,3);}
    @GameTest(templateName=EMPTY_STRUCTURE,tickLimit=20)
    public void piston(TestContext context){CircuitCase.run(context,4);}
}
