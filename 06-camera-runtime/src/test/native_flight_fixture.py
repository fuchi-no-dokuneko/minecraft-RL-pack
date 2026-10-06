from flight_probe import FlightProbe
from uat_recording import camera

t=FlightProbe('b','native-flight-fixture')
try:
    t.setup();camera(t,(.5,72,-15.5),(-2,64,-10.5),fov=65)
finally:t.close()
print('NATIVE_FLIGHT_FIXTURE_READY',flush=True)
