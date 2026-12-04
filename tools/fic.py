# ---------------- Fiktion: Häuser und Völker (Film/Serie-nah) ----------------
# Teile werden einzeln exportiert und im Spiel zusammengesetzt:
#   fl_* Beine, fa_* Arme, fb_<stil> Körper/Rüstung/Helm, fg_<stil>_<art> Ausrüstung, fcape Umhang, wolf Tier
def legsF(kind):
    for s,lt in((1,1),(-1,2)):
        y=.1*s
        if kind=="mnt" or kind=="mntb":
            th="skin" if kind=="mntb" else "pants"
            cyl(.09,.075,(0,y,HIP),(.32,y*2.3,HIP-.12),reg=th);cyl(.065,.05,(.32,y*2.3,HIP-.12),(.28,y*2.4,HIP-.55),reg="boot" if kind=="mnt" else "skin")
            box((.2,.08,.07),(.34,y*2.4,HIP-.58),reg="boot" if kind=="mnt" else "horse",bev=.02);continue
        th="skin" if kind in("bare","hob") else "pants"
        tube([(0,y,HIP+.02),(.01,y*1.03,.72),(.022,y*1.05,.5)],[.105,.085,.066],reg=th,limb=lt)
        if kind=="std":
            tube([(.022,y*1.05,.5),(.0,y*1.05,.32),(-.005,y*1.05,.1)],[.072,.068,.052],reg="boot",limb=lt)
            torus(.07,.012,(.0,y*1.05,.42),reg="boot",seg=10)
            sph(.062,(.06,y*1.05,.05),sc=(2.1,.85,.8),reg="boot",limb=lt,seg=12,ring=8)
        elif kind=="bare":
            tube([(.022,y*1.05,.5),(.0,y*1.05,.32),(-.005,y*1.05,.1)],[.062,.058,.044],reg="skin",limb=lt)
            for zz in(.15,.25,.35):torus(.05,.008,(0,y*1.05,zz),reg="horse",seg=10)
            sph(.058,(.06,y*1.05,.04),sc=(2.0,.8,.6),reg="horse",limb=lt,seg=12,ring=8)
        else:   # Hobbitfüße: barfuß, groß, behaart
            tube([(.022,y*1.05,.5),(.0,y*1.05,.32),(-.005,y*1.05,.1)],[.064,.06,.05],reg="skin",limb=lt)
            sph(.075,(.08,y*1.05,.045),sc=(2.3,1.05,.65),reg="skin",limb=lt,seg=12,ring=8)
            sph(.05,(.05,y*1.05,.09),sc=(1.6,1,.6),reg="hair",limb=lt,seg=8,ring=6)
def armsF(pose,sl):
    fore="skin" if sl=="skin" else sl
    for s,lt in((1,3),(-1,4)):
        y=.215*s
        sph(.075,(0,y,SH-.025),sc=(1,1,.85),reg=sl,limb=lt if pose=="down" else 0,seg=10,ring=6)
        if pose=="down":
            tube([(0,y,SH-.01),(.01,y*1.06,1.28),(.02,y*1.08,1.15)],[.072,.064,.056],reg=sl,limb=lt)
            tube([(.02,y*1.08,1.15),(.04,y*1.07,1.03),(.06,y*1.05,.9)],[.056,.05,.042],reg=fore,limb=lt)
            cyl(.054,.05,(.05,y*1.04,1.0),(.062,y*1.04,.9),reg="horse" if sl!="metal" else "metal",limb=lt)   # Armschiene/Handschuh
            sph(.045,(.07,y*1.03,.86),sc=(1,.8,1.25),reg="skin" if sl in("skin","coat") else "dark",limb=lt,seg=10,ring=8)
        else:
            hy=.09*s
            tube([(0,y,SH-.01),(.09,y*.95,1.3),(.18,y*.8,1.24)],[.072,.064,.056],reg=sl)
            tube([(.18,y*.8,1.24),(.28,(y*.8+hy)/2,1.25),(.38,hy,1.26)],[.056,.05,.042],reg=fore)
            cyl(.052,.048,(.3,(y*.8+hy)/2,1.25),(.37,hy,1.26),reg="horse" if sl!="metal" else "metal")
            sph(.046,(.41,hy,1.26),sc=(1.2,.9,.9),reg="skin" if sl in("skin","coat") else "dark",seg=8,ring=6)
def headF(st):
    cyl(.056,.062,(0,0,1.5),(0,0,1.6),reg="skin")
    orc=st in("orc","uruk")
    sph(.118,(.005,0,1.71),sc=(1.0,.9,1.12) if not orc else (1.08,1.0,1.05),reg="skin",seg=18,ring=12)
    for s_ in(1,-1):
        sph(.016,(.103,.042*s_,1.735),sc=(.6,1,.8),reg="dark" if not orc else "gold",seg=6,ring=4)
        box((.02,.045,.012),(.108,.045*s_,1.765 if not orc else 1.755),reg="hair",rot=(0,0,-.25*s_ if orc else 0))
        if st in("elf","orc","uruk"):cyl(.025,.0,(-.005,.1*s_,1.72),(-.04,.16*s_,1.8),seg=6,reg="skin")   # spitze Ohren
        else:sph(.025,(-.005,.105*s_,1.70),sc=(.6,.5,1),reg="skin",seg=6,ring=4)
        if orc:cyl(.012,.0,(.11,.03*s_,1.63),(.12,.035*s_,1.69),seg=5,reg="white")                         # Hauer
    tube([(.1,0,1.645),(.108,0,1.64)],[.035 if not orc else .05,.03],reg="skin",seg=8)
    sph(.03,(.115,0,1.69),sc=(1.2,.8,1.1) if not orc else (1.1,1.3,.8),reg="skin",seg=6,ring=4)
    if st in("nord","knight","iron","rohan","gondor","lann"):tube([(.07,0,1.66),(.105,0,1.62),(.09,0,1.59)],[.08,.065,.03],reg="hair",seg=10,ell=.8,side=(0,1,0))
    if st=="wild":tube([(.06,0,1.68),(.11,0,1.6),(.09,0,1.5)],[.1,.09,.04],reg="hair",seg=10,ell=.8,side=(0,1,0))
    if st=="dwarf":tube([(.06,0,1.68),(.12,0,1.58),(.14,0,1.38),(.15,0,1.18),(.14,0,1.05)],[.11,.12,.11,.07,.025],reg="hair",seg=10,ell=.75,side=(0,1,0))
    if st not in("orc","uruk","unsul"):sph(.122,(-.015,0,1.75),sc=(1.0,.94,.82),reg="hair",seg=12,ring=6)
    if st in("elf","doth","wild"):tube([(-.08,0,1.74),(-.13,0,1.55),(-.14,0,1.35)] if st!="doth" else [(-.1,0,1.72),(-.15,0,1.4),(-.17,0,1.0)],[.1,.09,.06] if st!="doth" else [.04,.035,.025],reg="hair",seg=10,ell=.6,side=(0,1,0))
    if st=="hobbit":
        for i in range(10):a=i/10*6.283;sph(.04,(-.01+math.cos(a)*.085,math.sin(a)*.1,1.8+(.02 if i%2 else 0)),reg="hair",seg=6,ring=4)
def body0(reg="coat",pel="pants"):
    tube([(0,0,HIP-.06),(0,0,HIP+.02),(0,0,1.05),(.005,0,1.18),(.01,0,1.32),(0,0,1.43),(-.005,0,1.5)],[.15,.19,.165,.18,.205,.2,.1],reg=reg,seg=14,ell=.68,side=(0,1,0))
    tube([(0,0,HIP-.1),(0,0,HIP-.04),(0,0,HIP+.02)],[.13,.175,.19],reg=pel,seg=14,ell=.7,side=(0,1,0))
def skirt(reg,z0,z1,r0,r1,ell=.74,seg=18):
    tube([(0,0,z0),(0,0,(z0+z1)/2),(0,0,z1)],[r0,(r0+r1)/2,r1],reg=reg,seg=seg,ell=ell,side=(0,1,0),caps=False)
def pauld(reg="metal",n=1,r=.1):
    for s in(1,-1):
        for i in range(n):sph(r-.01*i,(-.01,.2*s,SH+.01-.05*i),sc=(1.05,1.0,.62),reg=reg,seg=12,ring=6)
def capeF(reg="shield",zb=.55,fur=False):
    bm=bmesh.new();rows=[]
    for j in range(7):
        t=j/6;z=1.45-(1.45-zb)*t;R=.19+.13*t;ring=[]
        for i in range(9):
            a=math.radians(-72+i*18);ring.append(bm.verts.new((-.07-math.cos(a)*R*.5-t*.04,math.sin(a)*R*1.0,z)))
        rows.append(ring)
    for j in range(6):
        for i in range(8):bm.faces.new((rows[j][i],rows[j][i+1],rows[j+1][i+1],rows[j+1][i]))
    me=bpy.data.meshes.new("c");bm.to_mesh(me);bm.free();o=bpy.data.objects.new("c",me);bpy.context.collection.objects.link(o)
    bpy.context.view_layer.objects.active=o;m=o.modifiers.new("s","SOLIDIFY");m.thickness=.025;bpy.ops.object.modifier_apply(modifier="s")
    for p in me.polygons:p.use_smooth=True
    tag(o,reg)
    if fur:torus(.15,.05,(-.03,0,1.5),reg="fur",seg=16)
def bodyF(st):
    headF(st)
    belt="dark"
    if st=="nord":
        body0("quilt");skirt("quilt",1.0,.52,.215,.27)
        pauld("metal",2,.11);tube([(0,0,1.44),(0,0,1.52)],[.13,.09],reg="metal",seg=14,caps=False)
        tube([(0,0,1.745),(0,0,1.81),(0,0,1.87),(0,0,1.91)],[.14,.137,.1,.03],reg="metal",seg=16,ell=1.05,side=(0,1,0))
        sph(.145,(-.035,0,1.715),sc=(.72,1.0,.72),reg="metal",seg=14,ring=8);box((.016,.026,.1),(.132,0,1.72),reg="metal")
        capeF("shield",.62,fur=True)
    elif st=="lann":
        body0("coat");skirt("quilt",1.0,.6,.22,.26)
        tube([(.0,0,1.02),(.005,0,1.18),(.012,0,1.32),(0,0,1.44)],[.178,.196,.22,.208],reg="metal",seg=16,ell=.72,side=(0,1,0))
        for i in range(4):torus(.2-.004*i,.008,(0,0,1.05+i*.1),reg="gold",seg=18)
        pauld("metal",3,.115)
        tube([(-.005,0,1.75),(0,0,1.82),(0,0,1.88),(0,0,1.92)],[.142,.14,.1,.03],reg="metal",seg=16,ell=1.06,side=(0,1,0))
        torus(.15,.012,(0,0,1.755),reg="gold",seg=18);box((.26,.02,.035),(-.02,0,1.92),reg="gold",bev=.008)
        sph(.145,(-.035,0,1.715),sc=(.72,1.0,.72),reg="metal",seg=14,ring=8)
        capeF("coat",.5);belt="gold"
    elif st=="knight":
        body0("mail","mail");skirt("mail",.76,.52,.235,.25)
        tube([(-.005,0,1.47),(0,0,1.38),(.008,0,1.22),(.004,0,1.02),(0,0,.86),(0,0,.64)],[.16,.215,.2,.2,.245,.268],reg="coat",seg=20,ell=.7,side=(0,1,0),caps=False)
        cyl(.075,.075,(.155,0,1.24),(.165,0,1.24),seg=14,reg="lite")
        pauld("metal",1,.1)
        tube([(0,0,1.745),(0,0,1.82),(0,0,1.9),(0,0,1.96)],[.14,.132,.08,.015],reg="metal",seg=16)
        box((.016,.026,.1),(.132,0,1.72),reg="metal");tube([(0,0,1.5),(0,0,1.6)],[.13,.14],reg="mail",seg=14,caps=False)
        capeF("shield",.6)
    elif st=="iron":
        body0("dark");skirt("horse",1.0,.6,.22,.25)
        tube([(.0,0,1.02),(.005,0,1.2),(.01,0,1.42)],[.18,.2,.21],reg="mail",seg=16,ell=.72,side=(0,1,0))
        pauld("dark",2,.105)
        tube([(0,0,1.745),(0,0,1.81),(0,0,1.87),(0,0,1.91)],[.142,.138,.1,.035],reg="metal",seg=16)
        for s in(1,-1):box((.16,.012,.1),(-.06,.14*s,1.85),reg="metal",rot=(.4*s,0,0))
        box((.016,.026,.1),(.132,0,1.72),reg="metal");sph(.145,(-.035,0,1.715),sc=(.72,1.0,.72),reg="metal",seg=14,ring=8)
        torus(.15,.03,(0,0,1.5),reg="fur",seg=14)
    elif st=="dorn":
        body0("cloth");skirt("cloth",1.0,.45,.22,.28)
        tube([(.0,0,1.06),(.005,0,1.22),(.01,0,1.42)],[.175,.195,.205],reg="bronze",seg=16,ell=.7,side=(0,1,0))
        for s in(1,-1):box((.04,.07,.6),(.18,0,1.15),reg="coat",rot=(.6*s,0,0))
        tube([(0,0,1.75),(0,0,1.82),(0,0,1.94),(0,0,2.04)],[.14,.13,.06,.01],reg="bronze",seg=16)
        tube([(-.05,0,1.7),(-.1,0,1.55),(-.12,0,1.45)],[.13,.15,.16],reg="coat",seg=12,ell=.6,side=(0,1,0),caps=False)
        belt="coat"
    elif st=="unsul":
        body0("skin","horse");skirt("horse",.98,.62,.21,.25)
        for i in range(10):a=i/10*6.283;box((.06,.1,.32),(math.cos(a)*.24,math.sin(a)*.24,.78),reg="horse",rot=(0,0,a))
        for s in(1,-1):box((.03,.05,.62),(.18,0,1.18),reg="horse",rot=(.55*s,0,0))
        tube([(0,0,1.62),(0,0,1.72),(0,0,1.82),(0,0,1.95),(0,0,2.18)],[.15,.145,.12,.06,.006],reg="bronze",seg=16)
        tube([(-.01,0,1.55),(-.01,0,1.66)],[.16,.15],reg="bronze",seg=16,caps=False)
        belt="horse"
    elif st=="doth":
        body0("skin","pants")
        for s in(1,-1):box((.03,.14,.42),(.16,.11*s,1.25),reg="horse",bev=.01)
        tube([(-.02,0,1.05),(-.01,0,1.3),(-.02,0,1.44)],[.19,.205,.2],reg="horse",seg=14,ell=.5,side=(0,1,0),caps=False)
        for i in range(6):a=-1+i*.4;cyl(.025,.025,(math.cos(a)*.2,math.sin(a)*.2,HIP+.07),(math.cos(a)*.21,math.sin(a)*.21,HIP+.07),seg=8,reg="gold")
        belt="horse"
    elif st=="wild":
        body0("horse");skirt("fur",1.02,.6,.23,.29)
        tube([(-.04,0,1.5),(-.02,0,1.3),(0,0,1.05)],[.27,.28,.27],reg="fur",seg=16,ell=.8,side=(0,1,0),caps=False)
        capeF("fur",.7)
    elif st=="gondor":
        body0("mail","mail");skirt("mail",.8,.56,.235,.25)
        tube([(-.005,0,1.47),(0,0,1.38),(.008,0,1.22),(.004,0,1.02),(0,0,.86),(0,0,.6)],[.16,.215,.2,.2,.245,.27],reg="coat",seg=20,ell=.7,side=(0,1,0),caps=False)
        tube([(.0,0,1.06),(.005,0,1.22),(.012,0,1.4)],[.18,.2,.212],reg="metal",seg=16,ell=.72,side=(0,1,0))
        box((.015,.02,.26),(.165,0,1.16),reg="white")
        for s in(1,-1):
            box((.015,.09,.015),(.168,.05*s,1.22),reg="white",rot=(.6*s,0,0));box((.015,.07,.015),(.168,.04*s,1.13),reg="white",rot=(.5*s,0,0))
        for i in range(5):sph(.009,(.168,(i-2)*.035,1.33),reg="white",seg=5,ring=3)
        pauld("metal",2,.11)
        tube([(-.01,0,1.745),(0,0,1.82),(-.005,0,1.92),(-.02,0,2.0)],[.143,.14,.1,.03],reg="metal",seg=16,ell=1.1,side=(0,1,0))
        box((.36,.02,.05),(-.03,0,1.97),reg="metal",bev=.01);sph(.145,(-.035,0,1.715),sc=(.72,1.0,.72),reg="metal",seg=14,ring=8)
        for s in(1,-1):box((.2,.01,.14),(-.03,.155*s,1.88),reg="metal",rot=(.25*s,.0,0));box((.06,.012,.12),(.07,.13*s,1.68),reg="metal",rot=(.12*s,0,0))
    elif st=="rohan":
        body0("coat");skirt("coat",1.0,.6,.22,.27)
        tube([(.0,0,1.0),(.005,0,1.2),(.01,0,1.43)],[.2,.21,.215],reg="mail",seg=16,ell=.72,side=(0,1,0))
        skirt("mail",.98,.72,.235,.26)
        pauld("metal",1,.1)
        tube([(0,0,1.745),(0,0,1.81),(0,0,1.87),(0,0,1.92)],[.142,.138,.105,.04],reg="metal",seg=16)
        torus(.143,.012,(0,0,1.75),reg="gold",seg=18);box((.016,.026,.1),(.132,0,1.72),reg="metal");sph(.145,(-.035,0,1.715),sc=(.72,1.0,.72),reg="metal",seg=14,ring=8)
        for s in(1,-1):box((.06,.012,.14),(.08,.13*s,1.62),reg="metal",rot=(.15*s,0,0))
        tube([(0,0,1.92),(-.12,0,1.95),(-.24,0,1.8),(-.28,0,1.5)],[.03,.05,.05,.02],reg="white",seg=8)
        capeF("shield",.62);belt="gold"
    elif st=="elf":
        body0("bronze","pants");skirt("bronze",1.0,.5,.215,.25)
        tube([(.0,0,1.02),(.005,0,1.22),(.012,0,1.42)],[.18,.2,.21],reg="bronze",seg=16,ell=.72,side=(0,1,0))
        for i in range(5):torus(.19+.004*i,.006,(0,0,1.0+i*.09),reg="gold",seg=18)
        tube([(-.01,0,1.745),(0,0,1.82),(-.03,0,1.92),(-.1,0,2.0),(-.19,0,2.03)],[.14,.135,.1,.05,.01],reg="bronze",seg=16,ell=1.0,side=(0,1,0));sph(.145,(-.035,0,1.715),sc=(.72,1.0,.72),reg="bronze",seg=14,ring=8)
        box((.03,.2,.025),(.12,0,1.76),reg="gold",rot=(0,-.4,0))
        capeF("shield",.45)
    elif st=="dwarf":
        body0("metal","mail");skirt("mail",.98,.6,.235,.27)
        tube([(.0,0,1.0),(.005,0,1.2),(.012,0,1.43)],[.2,.215,.225],reg="metal",seg=16,ell=.75,side=(0,1,0))
        for i in range(3):torus(.215,.012,(0,0,1.02+i*.14),reg="gold",seg=18)
        pauld("metal",3,.12)
        tube([(0,0,1.74),(0,0,1.81),(0,0,1.88),(0,0,1.93)],[.15,.146,.11,.04],reg="metal",seg=16)
        box((.025,.05,.13),(.135,0,1.72),reg="metal",bev=.01);sph(.145,(-.035,0,1.715),sc=(.72,1.0,.72),reg="metal",seg=14,ring=8);torus(.15,.02,(0,0,1.745),reg="gold",seg=18)
        for s in(1,-1):box((.12,.02,.06),(-.02,.15*s,1.86),reg="gold",rot=(.3*s,0,0))
        belt="gold"
    elif st=="hobbit":
        body0("cloth","pants");tube([(.0,0,1.0),(.005,0,1.2),(.01,0,1.42)],[.18,.2,.205],reg="coat",seg=16,ell=.72,side=(0,1,0),caps=False)
        for i in range(3):sph(.01,(.19,0,1.06+i*.1),reg="gold",seg=5,ring=3)
        capeF("shield",.75)
    elif st=="orc":
        body0("dark","horse");skirt("horse",1.0,.62,.22,.26)
        for i in range(3):box((.06,.32,.1),(.17,0,1.05+i*.13),reg="metal",rot=(0,.1,0),bev=.01)
        sph(.12,(-.01,.2,SH+.02),sc=(1,1,.6),reg="metal",seg=8,ring=5);sph(.1,(-.01,-.21,SH),sc=(1,1,.6),reg="dark",seg=8,ring=5)
        tube([(0,0,1.75),(0,0,1.82),(0,0,1.88)],[.15,.14,.08],reg="metal",seg=10)
        for i in range(5):a=i/5*6.283+.6;cyl(.025,.0,(math.cos(a)*.1,math.sin(a)*.1,1.84),(math.cos(a)*.15,math.sin(a)*.15,2.0),seg=5,reg="metal")
        sph(.145,(-.035,0,1.715),sc=(.72,1.0,.72),reg="metal",seg=14,ring=8)
    elif st=="uruk":
        body0("dark","horse");skirt("horse",1.0,.58,.23,.27)
        tube([(.0,0,1.0),(.005,0,1.2),(.012,0,1.43)],[.2,.215,.225],reg="metal",seg=12,ell=.74,side=(0,1,0))
        pauld("metal",2,.12)
        tube([(-.01,0,1.6),(0,0,1.7),(0,0,1.8),(0,0,1.88)],[.155,.15,.13,.06],reg="metal",seg=14)
        box((.02,.2,.16),(.135,0,1.72),reg="metal",bev=.01);box((.012,.07,.09),(.147,0,1.76),reg="white");
        for i in range(4):box((.012,.015,.05),(.147,(i-1.5)*.02,1.82),reg="white")
    elif st=="harad":
        body0("coat");skirt("coat",1.0,.18,.22,.3)
        for s in(1,-1):box((.03,.06,.62),(.18,0,1.18),reg="gold",rot=(.55*s,0,0))
        tube([(0,0,1.74),(0,0,1.8),(0,0,1.87),(0,0,1.93)],[.145,.15,.13,.06],reg="dark",seg=14)
        for i in range(3):torus(.145-.01*i,.025,(0,0,1.77+i*.05),rot=(0,.15,0),reg="dark",seg=14)
        box((.03,.2,.09),(.12,0,1.63),reg="gold",bev=.01)
        belt="gold"
    elif st=="jeru":
        body0("mail","mail");skirt("mail",.76,.52,.235,.25)
        tube([(-.005,0,1.47),(0,0,1.38),(.008,0,1.22),(.004,0,1.02),(0,0,.86),(0,0,.6)],[.16,.215,.2,.2,.245,.27],reg="coat",seg=20,ell=.7,side=(0,1,0),caps=False)
        torus(.268,.016,(0,0,.61),rot=(0,0,0),reg="shield",seg=22)
        jcross(.162,1.17,1.15)
        pauld("mail",1,.1)
        tube([(0,0,1.6),(0,0,1.72),(0,0,1.84),(0,0,1.9),(0,0,1.92)],[.146,.149,.142,.12,.05],reg="metal",seg=18)
        box((.012,.2,.022),(.147,0,1.76),reg="dark");box((.012,.03,.14),(.148,0,1.69),reg="lite")
        for i in range(6):sph(.008,(.147,(i-2.5)*.02,1.66),reg="dark",seg=4,ring=3)
        tube([(0,0,1.5),(0,0,1.61)],[.13,.144],reg="mail",seg=14,caps=False)
        capeF("shield",.6)
    torus(.2,.025,(0,0,HIP+.07),reg=belt,seg=18)
def jcross(x,z,s,reg="lite",y=0):
    box((.012,.05*s,.32*s),(x,y,z),reg=reg);box((.012,.24*s,.05*s),(x,y,z+.04*s),reg=reg)
    for dy,dz in((-.08,.1),(.08,.1),(-.08,-.06),(.08,-.06)):box((.012,.022*s,.07*s),(x,y+dy*s,z+dz*s),reg=reg);box((.012,.06*s,.02*s),(x,y+dy*s,z+dz*s+.01*s),reg=reg)
def baldwinF():
    """Balduin IV.: weiße Kapuze, Silbermaske mit Gesicht, Krone, langes Gewand, blauer Umhang (Reiterhaltung, ohne Beine/Arme)."""
    body0("coat","coat")
    tube([(-.005,0,1.47),(0,0,1.38),(.008,0,1.22),(.004,0,1.02),(0,0,.86),(0,0,.5)],[.165,.222,.207,.207,.262,.3],reg="coat",seg=22,ell=.72,side=(0,1,0),caps=False)
    torus(.3,.02,(0,0,.51),reg="shield",seg=22);torus(.2,.02,(0,0,1.46),reg="shield",seg=20);torus(.21,.028,(0,0,HIP+.07),reg="lite",seg=20)
    box((.012,.05,.92),(.2,0,1.0),reg="shield");jcross(.168,1.2,1.15)
    cyl(.056,.062,(0,0,1.5),(0,0,1.6),reg="coat")
    sph(.142,(-.02,0,1.74),sc=(.95,1.05,1.08),reg="coat",seg=18,ring=12)                    # Kapuze
    tube([(-.02,0,1.55),(-.01,0,1.48)],[.15,.2],reg="coat",seg=18,caps=False)               # Kapuzenkragen
    # Silbermaske mit geformtem Gesicht
    sph(.106,(.05,0,1.715),sc=(.62,.98,1.12),reg="metal",seg=20,ring=14)
    sph(.03,(.12,0,1.705),sc=(1.1,.7,1.6),reg="metal",seg=8,ring=6)                         # Nase
    for s_ in(1,-1):
        sph(.03,(.11,.045*s_,1.765),sc=(.8,1.2,.45),reg="metal",seg=8,ring=6)               # Brauenbogen
        box((.02,.032,.01),(.118,.042*s_,1.742),reg="dark",rot=(0,0,-.15*s_))               # Augenschlitz
        sph(.022,(.093,.058*s_,1.672),sc=(.6,1,.8),reg="metal",seg=8,ring=6)                  # Wangen
    box((.015,.04,.006),(.124,0,1.645),reg="dark");sph(.028,(.105,0,1.618),sc=(.9,1.2,.7),reg="metal",seg=8,ring=6)   # Mund, Kinn
    # Krone
    torus(.138,.017,(0,0,1.85),reg="lite",seg=22)
    for i in range(8):
        a=i/8*6.283;cx,cy=math.cos(a)*.138,math.sin(a)*.138
        cyl(.018,.0,(cx,cy,1.86),(cx,cy,1.94 if i%2==0 else 1.91),seg=5,reg="lite")
        if i%2==0:sph(.014,(cx,cy,1.945),reg="lite",seg=6,ring=4)
    capeF("shield",.48)
    cyl(.02,.02,(.4,-.09,1.26),(.1,-.09,2.4),seg=6,reg="lite");sph(.045,(.1,-.09,2.43),reg="lite")   # Zepter
def caparF(reg="coat"):
    """Pferdedecke, weich fallend, mit Kreuzen an den Seiten."""
    bm=bmesh.new();rows=[]
    for j in range(9):
        x=-.88+j*.19;ring=[]
        for i in range(13):
            a=math.radians(-100+i*200/12);R=.4+.02*math.sin(j*.7)
            zt=1.24+(.04 if -.4<x<.4 else 0);y=math.sin(a)*R*1.05;z=zt+math.cos(a)*R*.55
            if abs(a)>math.radians(70):z=min(z,zt-.05)-(abs(a)-math.radians(70))*1.0;y=math.copysign(R*1.05+.02*(abs(a)-math.radians(70)),a)
            ring.append(bm.verts.new((x,y,z)))
        rows.append(ring)
    for j in range(8):
        for i in range(12):bm.faces.new((rows[j][i],rows[j][i+1],rows[j+1][i+1],rows[j+1][i]))
    me=bpy.data.meshes.new("cp");bm.to_mesh(me);bm.free();o=bpy.data.objects.new("cp",me);bpy.context.collection.objects.link(o)
    bpy.context.view_layer.objects.active=o;m=o.modifiers.new("s","SOLIDIFY");m.thickness=.02;bpy.ops.object.modifier_apply(modifier="s")
    for p in me.polygons:p.use_smooth=True
    tag(o,reg)
    for s in(1,-1):
        i0=len(PARTS);jcross(0,.95,1.3);
        for o2 in PARTS[i0:]:o2.data.transform(Matrix.Translation((-.15,.445*s,0))@Matrix.Rotation(math.radians(90*s),4,'Z'));o2.data.update()
# ---- Waffen
RH=(.07,-.22,.86);LH=(.07,.22,.86)
def sword(p=RH,L=.8,reg="metal",curved=False):
    x,y,z=p;cyl(.018,.018,(x,y,z+.04),(x,y,z-.1),seg=6,reg="dark");box((.03,.16,.03),(x,y,z+.06),reg="gold")
    if curved:tube([(x,y,z+.07),(x+.05,y,z+.4),(x+.18,y,z+.7)],[.022,.024,.012],reg=reg,seg=6,ell=.25,side=(1,0,0))
    else:box((.012,.05,L),(x+math.sin(.5)*L/2,y,z+.07+math.cos(.5)*L/2),reg=reg,rot=(0,.5,0))
def axe(p=RH,L=.9):
    x,y,z=p;cyl(.02,.02,(x,y,z-.15),(x,y,z+L),seg=6,reg="wood");box((.18,.012,.16),(x+.09,y,z+L-.08),reg="metal",bev=.01)
def spearF(L,tip="metal"):
    cyl(.022,.02,(.75,-.09,1.26),(.75-L*.92,-.09,1.26+L*.4),seg=6,reg="wood");cyl(.03,.0,(.75,-.09,1.26),(.98,-.09,1.25),seg=6,reg=tip)
def spear_down(L=2.3):
    cyl(.02,.02,(.08,-.24,.55),(.06,-.25,.55+L),seg=6,reg="wood");cyl(.028,.0,(.06,-.25,.55+L),(.06,-.25,.55+L+.28),seg=6,reg="metal")
def shR(r=.36,reg="shield",boss="metal",pos=(.3,.25,1.05)):
    x,y,z=pos;cyl(r+.025,r+.025,(x-.005,y,z),(x+.035,y,z),seg=22,reg=boss);cyl(r,r,(x+.03,y,z),(x+.05,y,z),seg=22,reg=reg);sph(.06,(x+.06,y,z),sc=(.6,1,1),reg=boss,seg=8,ring=6)
def shKite(reg="shield",emb="lite",pos=(.3,.25,1.05),h=1.0):
    x,y,z=pos;prof=[(0,.2,.45),(0,.13,.5),(0,0,.52),(0,-.13,.5),(0,-.2,.45),(0,-.19,.15),(0,-.12,-.15),(0,0,-.48),(0,.12,-.15),(0,.19,.15)]
    bm=bmesh.new();vs=[bm.verts.new((x+px,y+py*1.05,z+pz*h)) for px,py,pz in prof];f=bm.faces.new(vs)
    r=bmesh.ops.extrude_face_region(bm,geom=[f]);bmesh.ops.translate(bm,vec=(.035,0,0),verts=[e for e in r["geom"] if isinstance(e,bmesh.types.BMVert)])
    bmesh.ops.recalc_face_normals(bm,faces=bm.faces[:]);me=bpy.data.meshes.new("k");bm.to_mesh(me);bm.free();o=bpy.data.objects.new("k",me);bpy.context.collection.objects.link(o);tag(o,reg)
    if emb:sph(.09,(x+.04,y,z+.08),sc=(.2,1,1.15),reg=emb,seg=10,ring=8)
def shHeater(reg="shield",emb="lite",pos=(.3,.25,1.05)):
    x,y,z=pos;prof=[(0,.24,.32),(0,0,.34),(0,-.24,.32),(0,-.23,0),(0,-.15,-.22),(0,0,-.34),(0,.15,-.22),(0,.23,0)]
    bm=bmesh.new();vs=[bm.verts.new((x+px,y+py,z+pz)) for px,py,pz in prof];f=bm.faces.new(vs)
    r=bmesh.ops.extrude_face_region(bm,geom=[f]);bmesh.ops.translate(bm,vec=(.035,0,0),verts=[e for e in r["geom"] if isinstance(e,bmesh.types.BMVert)])
    bmesh.ops.recalc_face_normals(bm,faces=bm.faces[:]);me=bpy.data.meshes.new("h");bm.to_mesh(me);bm.free();o=bpy.data.objects.new("h",me);bpy.context.collection.objects.link(o);tag(o,reg)
    if emb:sph(.08,(x+.04,y,z+.04),sc=(.2,1,1.2),reg=emb,seg=10,ring=8)
def bowF(size=.55,reg="wood"):
    bpy.ops.mesh.primitive_torus_add(major_radius=size,minor_radius=.016,major_segments=20,minor_segments=5,location=(.42,.09,1.3),rotation=(math.pi/2,0,0))
    o=bpy.context.object;bm=bmesh.new();bm.from_mesh(o.data)
    for v in list(bm.verts):
        if v.co.x<-.05:bm.verts.remove(v)
    bm.to_mesh(o.data);bm.free();finish(o);tag(o,reg)
    cyl(.005,.005,(.42,.09,1.3+size),(.42,.09,1.3-size),seg=4,reg="white")
    cyl(.055,.045,(-.17,.1,1.55),(-.2,.12,.98),seg=8,reg="horse")
    for i in range(4):cyl(.006,.006,(-.17+i*.01,.1,1.55),(-.15+i*.01,.09,1.72),seg=4,reg="white")
def xbow():
    box((.6,.05,.06),(.35,0,1.26),reg="wood");box((.05,.7,.04),(.6,0,1.27),reg="metal",bev=.01);box((.12,.1,.12),(-.17,.12,1.0),reg="horse")
def lance():
    cyl(.022,.018,(.4,-.09,1.26),(-.6,-.09,2.7),seg=6,reg="wood");cyl(.03,.0,(-.6,-.09,2.7),(-.68,-.09,2.85),seg=6,reg="metal")
GEAR={
 "nord":{"inf":lambda:(sword(),shR(.34,"shield","metal")),"pik":lambda:(spearF(3.2),shR(.32,"shield","metal",(.36,.3,1.1))),"bow":lambda:bowF(.58),"rider":lambda:sword((.4,-.09,1.26),.8)},
 "lann":{"inf":lambda:(sword(),shHeater("coat","gold")),"pik":lambda:spearF(3.6),"bow":xbow,"rider":lance},
 "knight":{"inf":lambda:(sword(),shHeater("shield","lite")),"pik":lambda:(spearF(3.4),shHeater("shield","lite",(.36,.3,1.1))),"bow":lambda:bowF(.62),"rider":lance},
 "iron":{"inf":lambda:(axe(),shR(.33,"dark","metal")),"pik":lambda:spearF(3.0),"bow":lambda:(axe((.42,.09,1.0),.5),axe(RH,.5)),"rider":lambda:axe((.4,-.09,1.2),.8)},
 "dorn":{"inf":lambda:(spear_down(2.2),shR(.36,"coat","bronze")),"pik":lambda:(spearF(3.2,"bronze"),shR(.36,"coat","bronze",(.36,.3,1.1))),"bow":lambda:bowF(.55),"rider":lambda:spearF(2.6)},
 "unsul":{"inf":lambda:(spear_down(2.3),shR(.38,"bronze","bronze")),"pik":lambda:(spearF(3.0,"bronze"),shR(.38,"bronze","bronze",(.36,.3,1.1))),"bow":lambda:bowF(.5),"rider":lambda:sword((.4,-.09,1.26),.8)},
 "doth":{"inf":lambda:sword(RH,.7,curved=True),"pik":lambda:spearF(2.4),"bow":lambda:bowF(.45),"rider":lambda:(sword((.4,-.09,1.26),.7,curved=True),cyl(.055,.045,(-.17,.1,1.55),(-.2,.12,.98),seg=8,reg="horse"))},
 "wild":{"inf":lambda:axe(RH,.8),"pik":lambda:spearF(2.8,"bronze"),"bow":lambda:bowF(.55),"rider":lambda:axe((.4,-.09,1.2),.8)},
 "gondor":{"inf":lambda:(sword(),shKite("coat","white")),"pik":lambda:(spearF(3.4),shKite("coat","white",(.36,.3,1.1))),"bow":lambda:bowF(.62),"rider":lance},
 "rohan":{"inf":lambda:(spear_down(2.3),shR(.36,"shield","gold")),"pik":lambda:(spearF(3.2),shR(.36,"shield","gold",(.36,.3,1.1))),"bow":lambda:bowF(.55),"rider":lambda:(spearF(2.8),shR(.32,"shield","gold",(.05,.32,1.2)))},
 "elf":{"inf":lambda:sword(RH,.9,curved=True),"pik":lambda:spearF(2.8,"gold"),"bow":lambda:bowF(.72),"rider":lambda:spearF(2.6,"gold")},
 "dwarf":{"inf":lambda:(axe(RH,.75),shR(.34,"metal","gold")),"pik":lambda:spearF(2.6),"bow":xbow,"rider":lambda:axe((.4,-.09,1.2),.7)},
 "hobbit":{"inf":lambda:sword(RH,.45),"pik":lambda:spearF(2.0),"bow":lambda:bowF(.42),"rider":lambda:sword((.4,-.09,1.26),.45)},
 "orc":{"inf":lambda:(sword(RH,.7,"dark",curved=True),shR(.3,"dark","metal")),"pik":lambda:spearF(2.8,"dark"),"bow":lambda:bowF(.55,"dark"),"rider":lambda:sword((.4,-.09,1.26),.7,"dark",curved=True)},
 "uruk":{"inf":lambda:(sword(RH,.85,"metal"),shKite("dark","white",(.3,.25,1.0),1.15)),"pik":lambda:spearF(4.2,"dark"),"bow":xbow,"rider":lambda:sword((.4,-.09,1.26),.8,"metal",curved=True)},
 "jeru":{"inf":lambda:(sword(),shKite("shield","lite")),"pik":lambda:(spearF(3.4),shKite("shield","lite",(.36,.3,1.1))),"bow":xbow,"rider":lambda:(lance(),shKite("shield","lite",(.05,.33,1.25)))},
 "harad":{"inf":lambda:(spear_down(2.2),shR(.3,"coat","gold")),"pik":lambda:spearF(3.0,"gold"),"bow":lambda:bowF(.55),"rider":lambda:spearF(2.6,"gold")},
}
def wolf():
    tube([(-.75,0,.95),(-.5,0,.98),(-.1,0,.95),(.3,0,1.0),(.55,0,1.05)],[.1,.22,.26,.28,.22],reg="fur",seg=16,ell=1.1,side=(0,1,0))
    tube([(.5,0,1.08),(.68,0,1.22),(.8,0,1.28)],[.2,.16,.13],reg="fur",seg=14,ell=1.1,side=(0,1,0))
    tube([(.78,0,1.28),(.95,0,1.24),(1.1,0,1.16),(1.18,0,1.13)],[.13,.11,.07,.05],reg="fur",seg=12,ell=1.1,side=(0,1,0))
    sph(.02,(1.19,0,1.14),reg="dark",seg=6,ring=4)
    for s_ in(1,-1):
        sph(.02,(.98,.07*s_,1.3),reg="gold",seg=6,ring=4);cyl(.04,.0,(.85,.07*s_,1.38),(.86,.08*s_,1.5),seg=6,reg="fur")
    tube([(-.74,0,.97),(-.95,0,.9),(-1.15,0,.7)],[.07,.08,.03],reg="fur",seg=8)
    for (x,front) in((.42,True),(-.5,False)):
        for s_ in(1,-1):
            lt=5 if x*s_>0 else 6;y=.14*s_
            pts=[(x,y,.95),(x+.02,y,.62),(x,y,.32),(x+.04,y,.05)] if front else [(x,y,.95),(x-.1,y,.62),(x-.02,y,.32),(x+.02,y,.05)]
            tube(pts,[.09,.06,.04,.045],reg="fur",limb=lt,seg=10)
STYLES=list(GEAR.keys())
for lk in("std","bare","hob","mnt","mntb"):legsF(lk);export("fl_"+lk)
for pose in("down","aim"):
    for sl in("coat","skin","mail","metal","dark"):armsF(pose,sl);export(f"fa_{pose}_{sl}")
for st in STYLES:
    bodyF(st);export("fb_"+st)
    for kind,fn in GEAR[st].items():
        fn();export(f"fg_{st}_{kind}")
capeF("coat",.5);export("fcape")
baldwinF();export("bal_ldr")
caparF("coat");export("capar")
wolf();export("wolf")
exec(open(sys.argv[sys.argv.index("--python")+1].replace("build.py","hist.py")).read())
