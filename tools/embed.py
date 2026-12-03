import json
P='/home/user/diadem/index.html';s=open(P).read()
M=json.load(open('/tmp/claude-0/-home-user/896776f7-19d7-58b6-957d-74bfa4a6b514/scratchpad/bl/models.json'))
a=s.index('const MDL=')+len('const MDL=');b=s.index(',MDC={};',a)
s=s[:a]+json.dumps(M,separators=(',',':'))+s[b:];open(P,'w').write(s);print('embedded',len(s))
