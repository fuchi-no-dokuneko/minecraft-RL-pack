package mc.runtime;

import mc.runtime.mixin.*;
import net.minecraft.entity.ai.goal.*;
import net.minecraft.nbt.*;

final class GoalCheckpoint {
    static NbtCompound write(GoalSelector selector) {
        var n=new NbtCompound();var rows=new NbtList();
        for(var goal:selector.getGoals()) {
            var row=GoalFields.write(goal.getGoal());
            row.putString("class",goal.getGoal().getClass().getName());
            row.putInt("priority",goal.getPriority());row.putBoolean("running",goal.isRunning());rows.add(row);
        }
        n.put("goals",rows);var disabled=new NbtList();
        ((SelectorCheckpoint)selector).disabled().forEach(v->disabled.add(NbtString.of(v.name())));
        n.put("disabled",disabled);return n;
    }
    static void read(Core c,GoalSelector selector,NbtCompound n) {
        var rows=n.getList("goals",10);var access=(SelectorCheckpoint)selector;int index=0;
        if(rows.size()!=selector.getGoals().size())throw new IllegalStateException("GOAL_SET_MISMATCH");
        access.controls().clear();access.disabled().clear();
        n.getList("disabled",8).forEach(v->access.disabled().add(Goal.Control.valueOf(v.asString())));
        for(var goal:selector.getGoals()) {
            var row=rows.getCompound(index++);
            if(!row.getString("class").equals(goal.getGoal().getClass().getName())||row.getInt("priority")!=goal.getPriority())
                throw new IllegalStateException("GOAL_SET_MISMATCH");
            GoalFields.read(c,goal.getGoal(),row);
            ((RunningGoalCheckpoint)goal).running(row.getBoolean("running"));
            if(goal.isRunning())goal.getControls().forEach(control->access.controls().put(control,goal));
        }
    }
}
