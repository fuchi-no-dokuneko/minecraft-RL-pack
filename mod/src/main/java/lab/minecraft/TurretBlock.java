package lab.minecraft;

import com.mojang.serialization.MapCodec;
import net.minecraft.block.*;
import net.minecraft.block.entity.*;
import net.minecraft.util.math.BlockPos;
import net.minecraft.world.World;

public final class TurretBlock extends BlockWithEntity {
    public static final MapCodec<TurretBlock> CODEC=createCodec(TurretBlock::new);
    public TurretBlock(Settings settings){super(settings);}
    @Override protected MapCodec<? extends BlockWithEntity> getCodec(){return CODEC;}
    @Override public BlockEntity createBlockEntity(BlockPos pos,BlockState state){return new Turret(pos,state);}
    @Override protected BlockRenderType getRenderType(BlockState state){return BlockRenderType.MODEL;}
    @Override public <T extends BlockEntity> BlockEntityTicker<T> getTicker(World world,BlockState state,BlockEntityType<T> type){
        return world.isClient?null:validateTicker(type,Registry.TURRET_TYPE,Turret::tick);
    }
}
