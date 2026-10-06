package mc.runtime;

import net.minecraft.block.BlockState;
import net.minecraft.nbt.*;
import net.minecraft.registry.RegistryKeys;
import net.minecraft.server.world.ServerWorld;
import net.minecraft.util.math.*;

record TerrainCell(String dimension,BlockPos position,BlockState state,NbtCompound entity) {
    static TerrainCell loaded(ServerWorld world,BlockPos pos,net.minecraft.world.chunk.WorldChunk chunk) {
        var nbt=chunk.getPackedBlockEntityNbt(pos,world.getRegistryManager());
        return new TerrainCell(world.getRegistryKey().getValue().toString(),pos.toImmutable(),
            chunk.getBlockState(pos),nbt==null?null:nbt.copy());
    }
    static TerrainCell capture(ServerWorld world,BlockPos pos) {
        var blockEntity=world.getBlockEntity(pos);
        return new TerrainCell(world.getRegistryKey().getValue().toString(),pos.toImmutable(),
            world.getBlockState(pos),blockEntity==null?null:blockEntity.createNbtWithIdentifyingData(world.getRegistryManager()));
    }
    String key() {return dimension+":"+position.asLong();}
    NbtCompound write() {
        var n=new NbtCompound();n.putString("dimension",dimension);n.putLong("position",position.asLong());
        n.put("block",NbtHelper.fromBlockState(state));if(entity!=null)n.put("entity",entity.copy());return n;
    }
    static TerrainCell read(Core c,NbtCompound n) {
        var blocks=c.server.getRegistryManager().getWrapperOrThrow(RegistryKeys.BLOCK);
        return new TerrainCell(n.getString("dimension"),BlockPos.fromLong(n.getLong("position")),
            NbtHelper.toBlockState(blocks,n.getCompound("block")),n.contains("entity")?n.getCompound("entity").copy():null);
    }
    void restore(Core c) {
        var world=Dimensions.world(c,dimension);
        world.setBlockState(position,state,2);
        var blockEntity=world.getBlockEntity(position);
        if(entity!=null&&blockEntity!=null) {
            blockEntity.read(entity.copy(),world.getRegistryManager());blockEntity.markDirty();
        }
        var box=new BlockBox(position);
        ScheduledQueues.clear(world,box);world.clearUpdatesInArea(box);
    }
}
