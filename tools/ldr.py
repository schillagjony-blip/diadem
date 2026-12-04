# ---------------- Persönliche Feldherrenfiguren ----------------
# lb_<körper>: Rumpf + Kopf (kurze Haare), lh_<kopfbedeckung>, lf_<bart/haar>, lw_<waffe> (Reiterhaltung)
def lbody(k):
    headH("rom")
    belt="dark"
    if k=="gen":
        body0("coat","coat");skirt("coat",.98,.68,.22,.25)
        tube([(.0,0,1.0),(.005,0,1.2),(.012,0,1.43)],[.182,.2,.222],reg="bronze",seg=18,ell=.72,side=(0,1,0))
        for s in(1,-1):sph(.05,(.17,.08*s,1.3),sc=(.5,1,.8),reg="bronze",seg=8,ring=6)
        for i in range(14):a=i/14*6.283;box((.05,.08,.22),(math.cos(a)*.225,math.sin(a)*.225,.88),reg="lite",rot=(0,0,a))
        torus(.19,.02,(.0,0,1.07),rot=(0,.15,0),reg="lite",seg=18);capeF("shield",.5);belt="bronze"
    elif k=="knight":
        body0("mail","mail");skirt("mail",.76,.52,.235,.25)
        tube([(-.005,0,1.47),(0,0,1.38),(.008,0,1.22),(.004,0,1.02),(0,0,.86),(0,0,.6)],[.16,.215,.2,.2,.245,.27],reg="coat",seg=20,ell=.7,side=(0,1,0),caps=False)
        emb("chev",(.12,0,1.18),.7);tube([(0,0,1.5),(0,0,1.6)],[.13,.13],reg="mail",seg=14,caps=False);capeF("shield",.5)
    elif k=="plate":
        body0("metal","metal");skirt("metal",.98,.72,.22,.25)
        for i in range(4):torus(.225+.008*i,.012,(0,0,.98-i*.07),reg="dark",seg=18)
        tube([(-.005,0,1.46),(.004,0,1.22),(0,0,1.0),(0,0,.74)],[.17,.205,.21,.255],reg="coat",seg=20,ell=.7,side=(0,1,0),caps=False)
        pauld("metal",3,.11);emb("fleur",(.13,0,1.18),.8)
    elif k=="c17":
        body0("coat","pants");skirt("coat",1.0,.62,.22,.27)
        tube([(.0,0,1.02),(.005,0,1.2),(.012,0,1.43)],[.18,.198,.218],reg="metal",seg=18,ell=.72,side=(0,1,0))
        cyl(.17,.2,(0,0,1.5),(0,0,1.47),seg=18,reg="white")
        box((.04,.08,.8),(.0,0,1.1),reg="lite",rot=(.75,0,0));sph(.06,(-.05,.2,.9),reg="lite",seg=8,ring=6)
    elif k=="c18":
        body0("coat","pants")
        tube([(-.005,0,1.47),(0,0,1.25),(-.02,0,1.0),(-.03,0,.62)],[.17,.215,.24,.28],reg="coat",seg=20,ell=.72,side=(0,1,0),caps=False)
        box((.03,.16,.5),(.17,0,1.15),reg="cloth",bev=.01)
        for s in(1,-1):box((.025,.07,.34),(.19,.08*s,1.27),reg="lite")
        box((.03,.06,.75),(.0,0,1.15),reg="lite",rot=(-.75,0,0));sph(.035,(.19,.1,1.3),sc=(.4,1,1),reg="gold",seg=8,ring=6)
    elif k=="c19":
        body0("coat","pants")
        for s in(1,-1):box((.05,.13,.48),(-.15,.08*s,.82),reg="coat",rot=(0,.12,0),bev=.01)
        box((.03,.14,.36),(.17,0,1.05),reg="white",bev=.01)
        for s in(1,-1):
            box((.025,.07,.34),(.2,.07*s,1.28),reg="lite");sph(.08,(-.005,.2*s,SH+.03),sc=(1.1,.9,.35),reg="gold",seg=12,ring=6)
            for i in range(6):cyl(.008,.008,(-.06+i*.025,.25*s,SH+.01),(-.06+i*.025,.27*s,SH-.06),seg=4,reg="gold")
        box((.03,.07,.78),(.0,0,1.15),reg="lite",rot=(.75,0,0));sph(.035,(.2,.1,1.32),sc=(.4,1,1),reg="gold",seg=8,ring=6)
        tube([(0,0,1.47),(0,0,1.56)],[.11,.075],reg="coat",seg=12,caps=False)
    elif k=="ww":
        body0("coat","pants");skirt("coat",1.02,.8,.215,.235)
        torus(.205,.024,(0,0,HIP+.08),reg="horse",seg=18);box((.025,.04,.75),(.0,0,1.15),reg="horse",rot=(.75,0,0))
        for s in(1,-1):box((.02,.08,.09),(.205,.1*s,1.3),reg="coat",bev=.008);box((.02,.04,.04),(.12,.08*s,1.52),reg="lite")
        for i in range(4):cyl(.014,.014,(.2,(i-1.5)*.03+.06,1.36),(.21,(i-1.5)*.03+.06,1.36),seg=8,reg="gold")
        tube([(0,0,1.45),(0,0,1.54)],[.11,.075],reg="coat",seg=12,caps=False);belt="horse"
    elif k=="robe":
        body0("coat","coat");skirt("coat",1.0,.5,.22,.3)
        for s in(1,-1):box((.03,.1,.6),(.16,.12*s,1.1),reg="shield",bev=.01)
        torus(.21,.04,(0,0,HIP+.08),reg="lite",seg=18);capeF("shield",.5);belt="lite"
    elif k=="bar":
        body0("coat","coat");skirt("coat",.98,.68,.22,.26)
        torus(.075,.016,(0,0,1.53),reg="gold",seg=14);capeF("fur",.55);torus(.17,.05,(-.03,0,1.5),reg="fur",seg=16)
    torus(.2,.025,(0,0,HIP+.07),reg=belt,seg=18)
def lhat(h):
    if h=="crown":
        torus(.135,.018,(0,0,1.84),reg="gold",seg=22)
        for i in range(8):a=i/8*6.283;cx,cy=math.cos(a)*.135,math.sin(a)*.135;cyl(.02,.0,(cx,cy,1.85),(cx,cy,1.94 if i%2==0 else 1.9),seg=5,reg="gold");sph(.016,(cx,cy,1.95),reg="gold",seg=6,ring=4) if i%2==0 else None
        sph(.02,(.135,0,1.84),reg="lite",seg=6,ring=4)
    elif h=="laurel":
        for i in range(16):
            a=-2.6+i*.33;cx,cy=math.cos(a)*.13-.01,math.sin(a)*.13
            sph(.03,(cx,cy,1.8+abs(i-7.5)*.002),sc=(1.6,.6,.5),reg="gold",rot=(0,0,a+1.57),seg=6,ring=4)
    elif h=="corinth":
        tube([(-.05,0,1.8),(-.04,0,1.87),(-.06,0,1.95),(-.08,0,1.98)],[.14,.14,.11,.04],reg="bronze",seg=16,ell=1.08,side=(0,1,0))
        box((.13,.24,.1),(.02,0,1.86),reg="bronze",bev=.02)
        for i in range(9):a=-1.2+i*.3;box((.07,.03,.11),(math.cos(a+1.57)*.15*-1-.05,0,1.99+math.sin(a+1.57)*.07),reg="lite",rot=(0,a*.6,0))
    elif h=="tiara":
        cyl(.13,.12,(0,0,1.79),(0,0,2.0),seg=18,reg="gold");torus(.125,.012,(0,0,1.95),reg="lite",seg=18)
        for i in range(8):a=i/8*6.283;cyl(.015,.0,(math.cos(a)*.12,math.sin(a)*.12,2.0),(math.cos(a)*.12,math.sin(a)*.12,2.06),seg=4,reg="gold")
    elif h=="furhat":
        cyl(.15,.14,(0,0,1.78),(0,0,1.87),seg=18,reg="fur");tube([(0,0,1.86),(0,0,1.94),(0,0,1.99)],[.12,.1,.04],reg="coat",seg=14)
    elif h=="turban":
        for i in range(4):torus(.13-.008*i,.035,(0,0,1.8+i*.045),rot=(0,.15*(1 if i%2 else -1),0),reg="cloth",seg=18)
        sph(.08,(0,0,1.93),sc=(1,1,.6),reg="cloth",seg=10,ring=6);sph(.025,(.14,0,1.84),reg="gold",seg=6,ring=4);cyl(.006,.003,(.14,0,1.86),(.12,0,2.0),seg=4,reg="white")
    elif h=="hat17":
        cyl(.3,.3,(0,0,1.8),(0,0,1.815),seg=22,reg="dark");tube([(0,0,1.81),(0,0,1.9),(0,0,1.95)],[.13,.125,.1],reg="dark",seg=16)
        tube([(-.05,.1,1.9),(-.15,.18,2.0),(-.3,.2,1.95)],[.04,.06,.03],reg="white",seg=8)
    elif h=="tricorne":
        cyl(.13,.12,(0,0,1.79),(0,0,1.9),seg=14,reg="dark")
        for i in range(3):
            a=i/3*6.283;c_,s_=math.cos(a),math.sin(a);px,py=-s_,c_
            tube([(c_*.15+px*.14,s_*.15+py*.14,1.83),(c_*.2,s_*.2,1.9),(c_*.15-px*.14,s_*.15-py*.14,1.83)],[.035,.045,.035],reg="dark",seg=6,ell=.35)
            box((.01,.28,.012),(c_*.19,s_*.19,1.9),reg="gold",rot=(0,0,a+1.57))
    elif h in("bicorne","bicorne_side"):
        rot=0 if h=="bicorne" else 1.5708
        bm_=lambda a:None
        prof=[(-.3,1.8),(-.18,1.95),(0,2.02),(.18,1.95),(.3,1.8)]
        bm=bmesh.new();vs=[bm.verts.new((0,x,z)) for x,z in prof]+[bm.verts.new((0,.25,1.79)),bm.verts.new((0,-.25,1.79))]
        f=bm.faces.new([vs[0],vs[1],vs[2],vs[3],vs[4],vs[5],vs[6]][::-1]);r=bmesh.ops.extrude_face_region(bm,geom=[f]);bmesh.ops.translate(bm,vec=(.1,0,0),verts=[e for e in r["geom"] if isinstance(e,bmesh.types.BMVert)])
        bmesh.ops.translate(bm,vec=(-.05,0,0),verts=bm.verts[:])
        if rot:bmesh.ops.rotate(bm,cent=(0,0,0),matrix=Matrix.Rotation(rot,3,'Z'),verts=bm.verts[:])
        bmesh.ops.recalc_face_normals(bm,faces=bm.faces[:]);me=bpy.data.meshes.new("b");bm.to_mesh(me);bm.free();o=bpy.data.objects.new("b",me);bpy.context.collection.objects.link(o);tag(o,"dark")
        cx,cy=(.06,0) if not rot else (0,.06);cyl(.045,.045,(cx*0+(.06 if not rot else 0),(0 if not rot else .06),1.93),((.07 if not rot else 0),(0 if not rot else .07),1.93),seg=10,reg="lite")
    elif h=="pick":
        tube([(0,0,1.76),(0,0,1.83),(-.005,0,1.89),(-.01,0,1.92)],[.135,.135,.105,.06],reg="dark",seg=16,ell=1.08,side=(0,1,0))
        box((.16,.25,.012),(.07,0,1.765),reg="dark",rot=(0,-.25,0));cyl(.022,.012,(-.01,0,1.92),(-.01,0,2.04),seg=8,reg="gold");box((.01,.08,.09),(.135,0,1.82),reg="gold")
    elif h in("peak","peakgog"):
        cyl(.125,.15,(0,0,1.78),(0,0,1.88),seg=18,reg="coat");cyl(.155,.15,(0,0,1.88),(0,0,1.9),seg=18,reg="coat")
        torus(.128,.015,(0,0,1.8),reg="lite",seg=18);box((.12,.22,.012),(.13,0,1.79),reg="dark",rot=(0,-.25,0));sph(.02,(.15,0,1.84),reg="gold",seg=6,ring=4)
        if h=="peakgog":
            for s_ in(1,-1):cyl(.035,.035,(.1,.05*s_,1.92),(.12,.05*s_,1.94),seg=10,reg="cloth")
            box((.02,.12,.015),(.11,0,1.93),reg="horse")
    elif h=="beret":
        sph(.15,(-.01,.03,1.83),sc=(1.05,1.1,.35),reg="dark",seg=16,ring=8);sph(.025,(.1,.06,1.85),reg="gold",seg=6,ring=4);sph(.02,(.1,.1,1.85),reg="lite",seg=6,ring=4)
    elif h=="m1star":
        tube([(0,0,1.7),(0,0,1.73),(0,0,1.8),(0,0,1.86),(0,0,1.885)],[.155,.137,.132,.1,.04],reg="shield",seg=18,ell=1.05,side=(0,1,0))
        for i in range(3):sph(.018,(.12,(i-1)*.04,1.79),sc=(.3,1,1),reg="white",seg=5,ring=4)
    elif h=="kepi":
        cyl(.13,.12,(0,0,1.79),(0,0,1.95),seg=16,reg="lite");box((.1,.2,.012),(.12,0,1.8),reg="dark",rot=(0,-.2,0));torus(.122,.012,(0,0,1.85),reg="gold",seg=16)
    elif h=="feather":
        torus(.13,.02,(0,0,1.8),reg="horse",seg=16)
        for i in range(5):box((.012,.025,.25),(-.12,(i-2)*.03,1.95),reg="white" if i%2 else "lite",rot=((i-2)*.15,-.35,0))
def lface(f):
    if f=="beard":tube([(.06,0,1.68),(.11,0,1.62),(.1,0,1.56)],[.1,.08,.035],reg="hair",seg=12,ell=.8,side=(0,1,0))
    elif f=="mous":
        for s_ in(1,-1):tube([(.118,0,1.665),(.115,.04*s_,1.66),(.11,.075*s_,1.67)],[.016,.014,.008],reg="hair",seg=6)
    elif f=="goatee":tube([(.1,0,1.63),(.11,0,1.59),(.095,0,1.55)],[.03,.025,.01],reg="hair",seg=8)
    elif f=="long":tube([(-.08,0,1.76),(-.13,0,1.6),(-.14,0,1.46)],[.12,.11,.07],reg="hair",seg=12,ell=.65,side=(0,1,0))
    elif f=="wig":
        for s_ in(1,-1):sph(.04,(-.03,.12*s_,1.72),sc=(1,.6,1),reg="hair",seg=8,ring=6)
        tube([(-.12,0,1.68),(-.14,0,1.55)],[.03,.025],reg="dark",seg=8)
    elif f=="bob":tube([(-.02,0,1.8),(-.06,0,1.66)],[.135,.14],reg="hair",seg=14,caps=False)
def lweap(w):
    if w=="sword":box((.012,.05,.85),(.55,-.09,1.62),reg="metal",rot=(0,.35,0));box((.03,.16,.03),(.42,-.09,1.26),reg="gold")
    elif w=="baton":cyl(.025,.025,(.36,-.09,1.2),(.5,-.09,1.45),seg=8,reg="lite");sph(.028,(.5,-.09,1.45),reg="gold",seg=6,ring=4)
    elif w=="scepter":cyl(.018,.018,(.4,-.09,1.2),(.25,-.09,2.1),seg=6,reg="gold");sph(.04,(.25,-.09,2.12),reg="gold")
    elif w=="banner":
        cyl(.02,.02,(.42,-.09,1.0),(.2,-.09,2.9),seg=6,reg="wood");box((.012,.75,.5),(.2,-.47,2.6),reg="white");emb("fleur",(.19,-.47,2.6),.8)
    elif w=="saber":tube([(.42,-.09,1.28),(.52,-.09,1.6),(.62,-.09,1.9)],[.02,.022,.01],reg="metal",seg=6,ell=.25,side=(1,0,0))
for k in("gen","knight","plate","c17","c18","c19","ww","robe","bar"):lbody(k);export("lb_"+k)
for h in("crown","laurel","corinth","tiara","furhat","turban","hat17","tricorne","bicorne","bicorne_side","pick","peak","peakgog","beret","m1star","kepi","feather"):lhat(h);export("lh_"+h)
for f in("beard","mous","goatee","long","wig","bob"):lface(f);export("lf_"+f)
for w in("sword","baton","scepter","banner","saber"):lweap(w);export("lw_"+w)
