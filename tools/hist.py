# ---------------- Historische Kulturen (Antike, Mittelalter, Ureinwohner) ----------------
def legsH(kind):
    for s,lt in((1,1),(-1,2)):
        y=.1*s
        if kind=="greave":
            tube([(0,y,HIP+.02),(.01,y*1.03,.72),(.022,y*1.05,.5)],[.105,.085,.066],reg="skin",limb=lt)
            tube([(.03,y*1.05,.52),(.012,y*1.05,.32),(.0,y*1.05,.12)],[.07,.068,.05],reg="bronze",limb=lt)
            sph(.058,(.06,y*1.05,.04),sc=(2.0,.8,.6),reg="horse",limb=lt,seg=12,ring=8)
        else:   # Plattenbeine
            tube([(0,y,HIP+.02),(.01,y*1.03,.72),(.022,y*1.05,.5)],[.11,.09,.072],reg="metal",limb=lt)
            sph(.06,(.035,y*1.05,.5),sc=(1.1,1,1),reg="metal",limb=lt,seg=10,ring=6)
            tube([(.022,y*1.05,.5),(.0,y*1.05,.32),(-.005,y*1.05,.1)],[.072,.068,.054],reg="metal",limb=lt)
            sph(.064,(.07,y*1.05,.045),sc=(2.2,.85,.7),reg="metal",limb=lt,seg=12,ring=8)
def ellipse_shield(w,h,pos,reg="shield",th=.035,curve=0.0,rect=False):
    x,y,z=pos;bm=bmesh.new();n=28;vs=[]
    for i in range(n):
        a=i/n*6.283;cy,cz=math.cos(a)*w,math.sin(a)*h
        if rect:cy=max(-w,min(w,math.cos(a)*w*1.25));cz=max(-h,min(h,math.sin(a)*h*1.25))
        vs.append(bm.verts.new((x-curve*(cy/w)**2,y+cy,z+cz)))
    f=bm.faces.new(vs);r=bmesh.ops.extrude_face_region(bm,geom=[f]);bmesh.ops.translate(bm,vec=(th,0,0),verts=[e for e in r["geom"] if isinstance(e,bmesh.types.BMVert)])
    bmesh.ops.recalc_face_normals(bm,faces=bm.faces[:]);me=bpy.data.meshes.new("e");bm.to_mesh(me);bm.free();o=bpy.data.objects.new("e",me);bpy.context.collection.objects.link(o)
    for p in me.polygons:p.use_smooth=True
    tag(o,reg)
def emb(kind,pos,s=1.0,reg="lite"):
    x,y,z=pos;x+=.045
    if kind=="lambda":
        box((.01,.04*s,.36*s),(x,y-.08*s,z),reg=reg,rot=(-.42,0,0));box((.01,.04*s,.36*s),(x,y+.08*s,z),reg=reg,rot=(.42,0,0))
    elif kind=="star":
        sph(.04*s,(x,y,z),sc=(.3,1,1),reg=reg,seg=8,ring=6)
        for i in range(16):
            a=i/16*6.283;L=(.17 if i%2==0 else .11)*s;box((.01,.016*s,L),(x,y+math.cos(a)*L/2,z+math.sin(a)*L/2),reg=reg,rot=(a-1.5708,0,0))
    elif kind=="star8":
        for i in range(2):box((.01,.18*s,.18*s),(x,y,z),reg=reg,rot=(i*.785,0,0))
        cyl(.05*s,.05*s,(x,y,z),(x+.012,y,z),seg=12,reg="dark")
    elif kind=="bolt":
        for a in(.6,-.6,0):box((.01,.03*s,.42*s),(x,y,z),reg=reg,rot=(a,0,0))
        for sd in(1,-1):box((.01,.22*s,.05*s),(x,y+.13*s*sd,z+.12*s),reg=reg,rot=(.3*sd,0,0))
    elif kind=="ring":
        for r_ in(.26,.16):
            bpy.ops.mesh.primitive_torus_add(major_radius=r_*s,minor_radius=.015*s,major_segments=24,minor_segments=4,location=(x,y,z),rotation=(0,math.pi/2,0));o=bpy.context.object;finish(o);tag(o,reg)
    elif kind=="chirho":
        box((.01,.035*s,.4*s),(x,y,z),reg=reg);box((.01,.035*s,.4*s),(x,y,z),reg=reg,rot=(.7,0,0));box((.01,.035*s,.4*s),(x,y,z),reg=reg,rot=(-.7,0,0))
        bpy.ops.mesh.primitive_torus_add(major_radius=.07*s,minor_radius=.016*s,major_segments=16,minor_segments=4,location=(x,y+.0,z+.2*s),rotation=(0,math.pi/2,0));o=bpy.context.object;finish(o);tag(o,reg)
    elif kind=="bend":
        for d_ in(-.09,.09):box((.01,.06*s,.7*s),(x,y+d_*s,z+d_*s),reg=reg,rot=(.75,0,0))
    elif kind=="fleur":
        for dy,dz in((-.1,.08),(.1,.08),(0,-.1)):sph(.045*s,(x,y+dy*s,z+dz*s),sc=(.3,1,1.3),reg=reg,seg=8,ring=6);box((.01,.06*s,.02*s),(x,y+dy*s,z+dz*s-.04*s),reg=reg)
    elif kind=="spine":
        box((.03,.06*s,.9*s),(x,y,z),reg=reg,bev=.01);sph(.07*s,(x+.02,y,z),sc=(.6,1,1.2),reg="metal",seg=8,ring=6)
    elif kind=="chev":
        for i in range(3):box((.01,.26*s,.04*s),(x,y,z+(.12-i*.12)*s),reg=reg)
def scutum(pos=(.3,.27,1.05),reg="shield",emk="bolt"):
    ellipse_shield(.32,.55,pos,reg,curve=.12,rect=True);sph(.07,(pos[0]+.05,pos[1],pos[2]),sc=(.6,1,1),reg="metal",seg=10,ring=6);emb(emk,pos,1.0)
def aspis(pos=(.3,.27,1.08),r=.44,emk=None):
    cyl(r+.025,r+.025,(pos[0]-.005,pos[1],pos[2]),(pos[0]+.035,pos[1],pos[2]),seg=24,reg="bronze");cyl(r,r,(pos[0]+.03,pos[1],pos[2]),(pos[0]+.05,pos[1],pos[2]),seg=24,reg="shield")
    if emk:emb(emk,(pos[0]+.01,pos[1],pos[2]),r/.44)
def rshield(pos=(.3,.25,1.05),r=.34,emk=None,rim="metal",reg="shield"):
    cyl(r+.025,r+.025,(pos[0]-.005,pos[1],pos[2]),(pos[0]+.035,pos[1],pos[2]),seg=22,reg=rim);cyl(r,r,(pos[0]+.03,pos[1],pos[2]),(pos[0]+.05,pos[1],pos[2]),seg=22,reg=reg)
    sph(.06,(pos[0]+.06,pos[1],pos[2]),sc=(.6,1,1),reg=rim,seg=8,ring=6)
    if emk:emb(emk,(pos[0]+.01,pos[1],pos[2]),r/.44)
def kite(pos=(.3,.25,1.05),reg="shield",emk=None):
    shKite(reg,None,pos)
    if emk:emb(emk,pos,.8)
def corinth(crest=True,reg="bronze"):
    tube([(-.02,0,1.6),(0,0,1.7),(0,0,1.8),(-.005,0,1.87),(-.02,0,1.9)],[.146,.14,.138,.11,.04],reg=reg,seg=18,ell=1.08,side=(0,1,0))
    box((.012,.07,.02),(.142,0,1.745),reg="dark");box((.012,.02,.1),(.142,0,1.69),reg="dark")
    if crest:
        for i in range(9):a=-1.2+i*.3;box((.07,.03,.11),(math.cos(a+1.57)*.15*-1,0,1.9+math.sin(a+1.57)*.07),reg="lite",rot=(0,a*.6,0))
        box((.3,.025,.07),(-.02,0,1.95),reg="lite",bev=.02)
def bodyH(st):
    hh={"roman":"rom","hoplite":"knight","maced":"rom","carth":"knight","persia":"knight","gaul":"gaul","steppe":"steppe","byz":"knight","germ":"nord","norman":"rom","sarac":"knight","plate15":"rom","native":"native"}[st]
    headH(hh)
    belt="dark"
    if st=="roman":
        body0("coat","coat");skirt("coat",.98,.7,.22,.25)
        tube([(.0,0,.92),(.005,0,1.2),(.01,0,1.43)],[.205,.21,.215],reg="mail",seg=16,ell=.72,side=(0,1,0))
        pauld("mail",1,.1)
        for i in range(5):box((.03,.02,.2),(.2,(i-2)*.035,.82),reg="dark")
        tube([(0,0,1.745),(0,0,1.81),(0,0,1.87),(0,0,1.91)],[.14,.137,.1,.03],reg="bronze",seg=16)
        cyl(.02,.025,(0,0,1.9),(0,0,1.95),seg=8,reg="bronze")
        for i in range(7):a=-1.0+i*.33;box((.06,.03,.1),(math.cos(a+1.57)*.1*-1,0,1.96+math.sin(a+1.57)*.05),reg="lite",rot=(0,a*.6,0))
        for s in(1,-1):box((.07,.012,.13),(.06,.135*s,1.68),reg="bronze",rot=(.1*s,0,0))
        sph(.145,(-.035,0,1.715),sc=(.72,1.0,.72),reg="bronze",seg=14,ring=8);torus(.15,.012,(0,0,1.745),reg="bronze",seg=18)
    elif st in("hoplite","carth"):
        body0("cloth","coat");skirt("cloth",1.0,.72,.21,.25)
        tube([(.0,0,1.0),(.005,0,1.2),(.012,0,1.43)],[.18,.198,.218],reg="bronze" if st=="hoplite" else "cloth",seg=16,ell=.72,side=(0,1,0))
        for i in range(12):a=i/12*6.283;box((.05,.09,.2),(math.cos(a)*.22,math.sin(a)*.22,.9),reg="lite" if st=="hoplite" else "cloth",rot=(0,0,a))
        if st=="hoplite":corinth()
        else:
            tube([(0,0,1.745),(0,0,1.81),(0,0,1.87),(0,0,1.91)],[.14,.137,.1,.03],reg="bronze",seg=16)
            for s in(1,-1):box((.08,.012,.13),(.06,.135*s,1.68),reg="bronze",rot=(.1*s,0,0))
            box((.24,.025,.08),(-.02,0,1.94),reg="lite",bev=.02);sph(.145,(-.035,0,1.715),sc=(.72,1.0,.72),reg="bronze",seg=14,ring=8)
        capeF("coat" if st=="hoplite" else "shield",.62)
    elif st=="maced":
        body0("cloth","cloth");skirt("cloth",1.0,.72,.21,.25)
        tube([(.0,0,1.0),(.005,0,1.2),(.012,0,1.43)],[.185,.2,.218],reg="cloth",seg=16,ell=.72,side=(0,1,0))
        for i in range(12):a=i/12*6.283;box((.05,.09,.2),(math.cos(a)*.22,math.sin(a)*.22,.9),reg="coat",rot=(0,0,a))
        for s in(1,-1):box((.03,.06,.2),(.17,.11*s,1.4),reg="coat")
        tube([(-.01,0,1.745),(0,0,1.82),(.03,0,1.9),(.09,0,1.95),(.15,0,1.95)],[.142,.14,.11,.06,.02],reg="bronze",seg=16,ell=1.0,side=(0,1,0))
        for s in(1,-1):box((.08,.012,.14),(.07,.135*s,1.68),reg="bronze",rot=(.1*s,0,0))
        sph(.145,(-.035,0,1.715),sc=(.72,1.0,.72),reg="bronze",seg=14,ring=8)
    elif st=="persia":
        body0("coat","coat");skirt("coat",1.0,.55,.22,.29)
        for i in range(3):torus(.2+.02*i,.012,(0,0,.62+i*.14),reg="lite",seg=18)
        box((.012,.06,.9),(.2,0,1.0),reg="lite")
        sph(.15,(-.01,0,1.75),sc=(1.0,1.02,1.12),reg="cloth",seg=16,ring=10);tube([(.02,0,1.62),(.0,0,1.55)],[.12,.13],reg="cloth",seg=14,caps=False)
        cyl(.06,.05,(-.17,.12,1.5),(-.2,.14,.95),seg=8,reg="horse")
        belt="lite"
    elif st=="gaul":
        body0("coat","coat");skirt("coat",.98,.74,.215,.25)
        torus(.075,.016,(0,0,1.53),reg="gold",seg=14)
        capeF("shield",.62)
    elif st=="steppe":
        body0("coat","coat");skirt("coat",1.0,.58,.22,.28)
        tube([(.0,0,1.0),(.005,0,1.2),(.012,0,1.43)],[.2,.21,.218],reg="quilt",seg=16,ell=.72,side=(0,1,0))
        box((.012,.04,.5),(.205,.03,1.2),reg="lite")
        tube([(0,0,1.745),(0,0,1.83),(0,0,1.95),(0,0,2.03)],[.14,.13,.06,.01],reg="metal",seg=16)
        torus(.15,.035,(0,0,1.755),reg="fur",seg=16);sph(.15,(-.045,0,1.67),sc=(.7,1.02,.85),reg="mail",seg=14,ring=8)
        belt="lite"
    elif st=="byz":
        body0("coat","coat");skirt("coat",1.0,.62,.215,.26)
        tube([(.0,0,1.0),(.005,0,1.2),(.012,0,1.43)],[.2,.21,.218],reg="metal",seg=16,ell=.72,side=(0,1,0))
        for i in range(4):torus(.21,.01,(0,0,1.05+i*.1),reg="dark",seg=18)
        pauld("metal",2,.1)
        tube([(0,0,1.745),(0,0,1.81),(0,0,1.88),(0,0,1.93)],[.142,.138,.1,.03],reg="metal",seg=16);torus(.143,.012,(0,0,1.75),reg="gold",seg=18)
        sph(.15,(-.045,0,1.67),sc=(.7,1.02,.85),reg="mail",seg=14,ring=8)
        capeF("shield",.6)
    elif st=="germ":
        body0("coat","coat");skirt("coat",.98,.7,.215,.25)
        tube([(.0,0,.95),(.005,0,1.2),(.012,0,1.43)],[.205,.21,.215],reg="mail",seg=16,ell=.72,side=(0,1,0))
        tube([(0,0,1.745),(0,0,1.81),(0,0,1.88),(0,0,1.92)],[.142,.138,.1,.03],reg="metal",seg=16)
        for i in range(4):a=i/4*6.283;tube([(math.cos(a)*.14,math.sin(a)*.14,1.75),(math.cos(a)*.09,math.sin(a)*.09,1.88),(0,0,1.92)],[.012,.01,.006],reg="bronze",seg=5)
        box((.016,.026,.1),(.132,0,1.72),reg="metal")
        capeF("shield",.62)
    elif st=="norman":
        body0("mail","mail");skirt("mail",.98,.5,.22,.27)
        tube([(0,0,1.745),(0,0,1.83),(0,0,1.93),(0,0,2.0)],[.142,.13,.07,.01],reg="metal",seg=16);box((.018,.03,.13),(.135,0,1.71),reg="metal")
        sph(.15,(-.045,0,1.67),sc=(.7,1.02,.85),reg="mail",seg=14,ring=8)
    elif st=="sarac":
        body0("mail","mail");skirt("mail",.8,.6,.22,.25)
        tube([(-.005,0,1.47),(0,0,1.38),(.008,0,1.22),(.004,0,1.02),(0,0,.86),(0,0,.58)],[.16,.215,.2,.2,.245,.27],reg="coat",seg=20,ell=.7,side=(0,1,0),caps=False)
        box((.012,.08,.85),(.15,0,1.0),reg="lite")
        tube([(0,0,1.74),(0,0,1.82),(0,0,1.92),(0,0,2.04)],[.14,.13,.07,.006],reg="metal",seg=16)
        for i in range(3):torus(.148-.012*i,.026,(0,0,1.76+i*.045),rot=(0,.18*(1 if i%2 else -1),0),reg="cloth",seg=16)
        sph(.15,(-.045,0,1.67),sc=(.7,1.02,.85),reg="mail",seg=14,ring=8)
        torus(.21,.035,(0,0,HIP+.07),reg="lite",seg=18);belt="lite"
    elif st=="plate15":
        body0("metal","metal");skirt("metal",.98,.72,.22,.25)
        for i in range(4):torus(.225+.008*i,.012,(0,0,.98-i*.07),reg="dark",seg=18)
        tube([(-.005,0,1.46),(.004,0,1.22),(0,0,1.0),(0,0,.74)],[.17,.205,.21,.255],reg="coat",seg=20,ell=.7,side=(0,1,0),caps=False)
        pauld("metal",3,.11)
        tube([(-.03,0,1.62),(0,0,1.75),(0,0,1.86),(-.01,0,1.9)],[.15,.145,.12,.06],reg="metal",seg=16,ell=1.1,side=(0,1,0))
        tube([(-.05,0,1.68),(-.2,0,1.66)],[.13,.04],reg="metal",seg=12)
        box((.03,.22,.03),(.13,0,1.77),reg="dark")
    elif st=="native":
        body0("skin","horse");skirt("horse",.98,.7,.2,.22)
        for i in range(3):box((.01,.2,.015),(.17,0,1.15+i*.06),reg="lite",rot=(0,0,0))
        box((.03,.04,.62),(.18,0,1.18),reg="horse",rot=(.55,0,0));cyl(.05,.04,(-.17,.12,1.5),(-.2,.14,.95),seg=8,reg="horse")
        belt="horse"
    torus(.2,.025,(0,0,HIP+.07),reg=belt,seg=18)
def headH(st):
    cyl(.056,.062,(0,0,1.5),(0,0,1.6),reg="skin")
    sph(.118,(.005,0,1.71),sc=(1.0,.9,1.12),reg="skin",seg=18,ring=12)
    for s_ in(1,-1):
        sph(.016,(.103,.042*s_,1.735),sc=(.6,1,.8),reg="dark",seg=6,ring=4);box((.02,.045,.012),(.108,.045*s_,1.765),reg="hair")
        sph(.025,(-.005,.105*s_,1.70),sc=(.6,.5,1),reg="skin",seg=6,ring=4)
    tube([(.1,0,1.645),(.108,0,1.64)],[.035,.03],reg="skin",seg=8);sph(.03,(.115,0,1.69),sc=(1.2,.8,1.1),reg="skin",seg=6,ring=4)
    if st in("knight","nord","steppe"):tube([(.07,0,1.66),(.105,0,1.62),(.09,0,1.59)],[.08,.065,.03],reg="hair",seg=10,ell=.8,side=(0,1,0))
    if st in("gaul","steppe"):
        for s_ in(1,-1):tube([(.115,0,1.665),(.11,.05*s_,1.655),(.095,.08*s_,1.6)],[.014,.012,.008],reg="hair",seg=6)
    if st=="native":
        for i in range(7):box((.05,.03,.06),(-.06+i*.025,0,1.84-abs(i-3)*.012),reg="hair")
        for s_ in(1,-1):box((.01,.03,.08),(.1,.05*s_,1.7),reg="lite")
    else:sph(.122,(-.015,0,1.75),sc=(1.0,.94,.82),reg="hair",seg=12,ring=6)
    if st=="gaul":tube([(-.08,0,1.74),(-.13,0,1.6),(-.14,0,1.48)],[.1,.09,.06],reg="hair",seg=10,ell=.6,side=(0,1,0))
def musket_down():
    cyl(.024,.028,(.12,-.22,.75),(.06,-.24,2.0),seg=6,reg="wood");cyl(.011,.011,(.06,-.24,1.85),(.055,-.24,2.08),seg=6,reg="metal")
def musket_aim():
    cyl(.025,.03,(.6,-.09,1.3),(-.2,-.09,1.18),seg=6,reg="wood");cyl(.01,.01,(.6,-.09,1.31),(.78,-.09,1.33),seg=5,reg="metal")
def pilum(L=2.0):
    cyl(.02,.02,(.75,-.09,1.26),(.75-L*.92,-.09,1.26+L*.4),seg=6,reg="wood");cyl(.009,.006,(.75,-.09,1.26),(1.1,-.09,1.24),seg=5,reg="metal")
def spara(pos=(.3,.26,1.05)):
    box((.03,.4,.75),pos,reg="wood",bev=.02);box((.035,.4,.05),(pos[0]+.01,pos[1],pos[2]+.2),reg="horse");box((.035,.4,.05),(pos[0]+.01,pos[1],pos[2]-.2),reg="horse")
GEARH={
 "roman":{"inf":lambda:(sword(RH,.55),scutum()),"pik":lambda:(pilum(2.0),scutum((.36,.32,1.1))),"bow":lambda:bowF(.55),"rider":lambda:(spearF(2.6),rshield((.05,.33,1.22),.32))},
 "hoplite":{"inf":lambda:(spear_down(2.5),aspis()),"pik":lambda:(spearF(2.8),aspis((.36,.3,1.12))),"bow":lambda:bowF(.5),"rider":lambda:spearF(2.6)},
 "maced":{"inf":lambda:(spear_down(2.4),aspis((.3,.27,1.08),.4,"star")),"pik":lambda:(spearF(5.6),aspis((.32,.26,1.2),.3,"star")),"bow":lambda:bowF(.5),"rider":lambda:spearF(3.2)},
 "carth":{"inf":lambda:(sword(RH,.6),ellipse_shield(.3,.5,(.3,.26,1.05)),emb("ring",(.3,.26,1.05),.8)),"pik":lambda:(spearF(2.8),ellipse_shield(.3,.5,(.36,.3,1.1)),emb("ring",(.36,.3,1.1),.8)),"bow":lambda:bowF(.45),"rider":lambda:(spearF(2.6),rshield((.05,.33,1.22),.3))},
 "persia":{"inf":lambda:(spear_down(2.1),spara()),"pik":lambda:(spearF(2.4),spara((.36,.3,1.1))),"bow":lambda:bowF(.55),"rider":lambda:spearF(2.6)},
 "gaul":{"inf":lambda:(sword(RH,.85),ellipse_shield(.27,.58,(.3,.26,1.02)),emb("spine",(.3,.26,1.02),.9)),"pik":lambda:(spearF(2.6),ellipse_shield(.27,.58,(.36,.3,1.1)),emb("spine",(.36,.3,1.1),.9)),"bow":lambda:bowF(.45),"rider":lambda:(spearF(2.6),ellipse_shield(.24,.5,(.05,.33,1.2)))},
 "steppe":{"inf":lambda:(sword(RH,.75,curved=True),rshield((.3,.25,1.05),.26,None,"metal","horse")),"pik":lambda:spearF(2.8),"bow":lambda:bowF(.48),"rider":lambda:(bowF(.45),sword((.4,-.09,1.26),.7,curved=True))},
 "byz":{"inf":lambda:(spear_down(2.3),rshield((.3,.26,1.05),.4,"chirho")),"pik":lambda:(spearF(3.0),rshield((.36,.3,1.1),.4,"chirho")),"bow":lambda:bowF(.55),"rider":lambda:(lance(),rshield((.05,.33,1.22),.32,"chirho"))},
 "germ":{"inf":lambda:(spear_down(2.2),rshield((.3,.26,1.05),.4,"ring","metal")),"pik":lambda:(spearF(2.8),rshield((.36,.3,1.1),.4,"ring")),"bow":lambda:bowF(.55),"rider":lambda:(spearF(2.8),rshield((.05,.33,1.22),.32,"ring"))},
 "norman":{"inf":lambda:(sword(),kite(emk="bend")),"pik":lambda:(spearF(3.0),kite((.36,.3,1.1),emk="bend")),"bow":lambda:bowF(.6),"rider":lambda:(lance(),kite((.05,.33,1.25),emk="bend"))},
 "sarac":{"inf":lambda:(sword(RH,.75,curved=True),rshield((.3,.25,1.05),.33,"star8","gold")),"pik":lambda:(spearF(3.0),rshield((.36,.3,1.1),.33,"star8","gold")),"bow":lambda:bowF(.48),"rider":lambda:(lance(),rshield((.05,.33,1.22),.3,"star8","gold"))},
 "plate15":{"inf":lambda:(sword(RH,.9),shHeater("coat",None),emb("fleur",(.3,.25,1.05),.9)),"pik":lambda:spearF(2.6),"bow":xbow,"rider":lambda:(lance(),shHeater("coat",None,(.05,.33,1.25)),emb("fleur",(.05,.33,1.25),.8))},
 "native":{"inf":lambda:(axe(RH,.5),musket_down()),"pik":lambda:spearF(2.4),"bow":musket_aim,"rider":lambda:spearF(2.4)},
}
HSTY={"roman":("bare","skin"),"hoplite":("greave","skin"),"maced":("greave","skin"),"carth":("greave","skin"),"persia":("std","coat"),"gaul":("std","coat"),"steppe":("std","coat"),"byz":("std","coat"),"germ":("std","coat"),"norman":("std","mail"),"sarac":("std","coat"),"plate15":("plate","metal"),"native":("std","skin")}
for lk in("greave","plate"):legsH(lk);export("fl_"+lk)
for st in GEARH:
    bodyH(st);export("fb_"+st)
    for kind,fn in GEARH[st].items():fn();export(f"fg_{st}_{kind}")
SPARTA={"inf":lambda:(spear_down(2.5),aspis(emk="lambda")),"pik":lambda:(spearF(2.8),aspis((.36,.3,1.12),emk="lambda")),"bow":lambda:bowF(.5),"rider":lambda:spearF(2.6)}
for kind,fn in SPARTA.items():fn();export(f"fg_sparta_{kind}")
exec(open(sys.argv[sys.argv.index("--python")+1].replace("build.py","ldr.py")).read())
