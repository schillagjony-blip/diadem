# Bettet die Blender-Modelle komprimiert ein: binärer Container (Kopf-JSON + Rohdaten) -> gzip -> base64 in const MDLZ
import json,gzip,base64,struct,sys
P=sys.argv[1] if len(sys.argv)>1 else '/home/user/diadem/index.html'
J=sys.argv[2] if len(sys.argv)>2 else '/tmp/claude-0/-home-user/896776f7-19d7-58b6-957d-74bfa4a6b514/scratchpad/bl/models.json'
s=open(P).read();M=json.load(open(J))
blob=bytearray();idx={}
for k,v in M.items():
    parts=[base64.b64decode(v[f]) for f in ('p','i','r','l')]
    idx[k]=[v['n'],v['t']]+[len(p) for p in parts]
    for p in parts:blob+=p
hdr=json.dumps(idx,separators=(',',':')).encode()
z=base64.b64encode(gzip.compress(struct.pack('<I',len(hdr))+hdr+bytes(blob),9)).decode()
a=s.index('const MDL=');b=s.index(',MDC={};',a)
s=s[:a]+'const MDL={},MDLZ="'+z+'"'+s[b:];open(P,'w').write(s);print('embedded',len(s))
