package mc.runtime;

import com.google.gson.*;

/** A committed batch can encounter conflicts caused by earlier actions. */
public final class ActionCommit {
    public static void run(Core c,ActorState a) {
        var op=a.skills.operation;if(op==null)return;a.skills.operation=null;
        String code="OK";
        try {
            CommitChecks.validate(c,a,op);
            Operations.execute(c,a,op);
        } catch(IllegalArgumentException conflict) {
            code=conflict.getMessage();
        }
        var result=Events.fields("request_id",a.skills.requestId,"actor_uuid",a.id,
            "action_type",op.get("action_type"),"code",code,"tick",c.clock.tick,
            "status",code.equals("OK")?"COMPLETED":"REJECTED","phase","COMMIT");
        c.events.emit("ACTION_RESULT",result);
        if(c.clock.pending!=null&&a.skills.requestId.equals(c.clock.pending.getIdentity().getRequestId()))
            c.clock.actionResults.add(result.deepCopy());
    }
}
