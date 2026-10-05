"""Release only the native UAT observer's current project control sessions."""
from native_probe import Probe

p=Probe()
try:
    state=p.read()
    if state.get('lease') or state.get('env_session_id'):
        rows=sum(a['species'] in {'human_r','witch_r'} for a in state['actors'])
        p.menu(rows);p.wait(lambda s:not s.get('lease') and not s.get('env_session_id'))
    print('NATIVE_CONTROL_RELEASED')
finally:p.close('uat-control-release')
