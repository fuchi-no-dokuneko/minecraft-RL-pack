package lab.minecraft.client;

import lab.minecraft.Actor;
import net.minecraft.client.render.entity.*;
import net.minecraft.client.render.entity.model.*;
import net.minecraft.client.util.math.MatrixStack;
import net.minecraft.util.Identifier;

public final class ActorRenderer extends BipedEntityRenderer<Actor,BipedEntityModel<Actor>> {
    public ActorRenderer(EntityRendererFactory.Context context){
        super(context,new BipedEntityModel<>(context.getPart(EntityModelLayers.ZOMBIE)),.5f);
    }
    @Override public Identifier getTexture(Actor actor){return Identifier.of("minecraft_rl","textures/entity/actor.png");}
    @Override public boolean shouldRender(Actor actor,net.minecraft.client.render.Frustum frustum,double x,double y,double z){
        return !actor.getUuidAsString().equals(CameraRig.hiddenActor)&&super.shouldRender(actor,frustum,x,y,z);
    }
    @Override protected void scale(Actor actor,MatrixStack matrices,float tickDelta){
        if(actor.data.variant_id.equals("enhanced"))matrices.scale(1.2f,1.2f,1.2f);
    }
}
