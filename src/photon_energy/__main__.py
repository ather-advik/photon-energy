import argparse, json
from . import solve
p=argparse.ArgumentParser(description='Convert wavelength to photon energy in joules and electronvolts.')
p.add_argument("payload",help="JSON object of function inputs")
a=p.parse_args()
print(json.dumps(solve(**json.loads(a.payload)),indent=2))
