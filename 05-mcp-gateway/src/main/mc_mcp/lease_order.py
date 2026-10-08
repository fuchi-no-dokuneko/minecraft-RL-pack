"""Cached control replies must not undo newer local lease bookkeeping."""
class LeaseOrder:
    def __init__(self):self.latest={}

    def accept(self,result,resource):
        key=result['world_uuid'],resource
        version=result['incarnation'],result['observation']['command_seq']
        if version<=self.latest.get(key,(-1,-1)):return False
        self.latest[key]=version
        return True
