# Diadem – Figuren in Blender bauen und kompakt exportieren
import bpy, bmesh, math, json, base64, struct, sys
from mathutils import Vector, Matrix, Euler
OUT=sys.argv[sys.argv.index("--")+1]
# Regionen (Farben werden im Spiel je Seite/Epoche gesetzt)
R=dict(coat=0,lite=1,shield=2,skin=3,metal=4,dark=5,white=6,wood=7,boot=8,hair=9,bronze=10,pants=11,cloth=12,gold=13,horse=14,mane=15,hoof=16,mail=17,fur=18,quilt=19)
def clear():
    bpy.ops.object.select_all(action='SELECT');bpy.ops.object.delete()
    for m in list(bpy.data.meshes):bpy.data.meshes.remove(m)
PARTS=[]
QF=.6
def QS(n,mn=5):return max(mn,int(round(n*QF)))
def tag(o,reg,limb=0):
    me=o.data
    a=me.attributes.new("reg","INT","POINT");b=me.attributes.new("limb","INT","POINT")
    for i in range(len(me.vertices)):a.data[i].value=R[reg];b.data[i].value=limb
    PARTS.append(o);return o
def finish(o,smooth=True):
    bpy.context.view_layer.objects.active=o;o.select_set(True)
    bpy.ops.object.transform_apply(location=True,rotation=True,scale=True)
    if smooth:
        for p in o.data.polygons:p.use_smooth=True
    o.select_set(False);return o
def sph(r,loc,sc=(1,1,1),seg=12,ring=8,reg="coat",limb=0,rot=(0,0,0)):
    seg=QS(seg);ring=QS(ring,4)
    bpy.ops.mesh.primitive_uv_sphere_add(segments=seg,ring_count=ring,radius=r,location=loc,rotation=rot)
    o=bpy.context.object;o.scale=sc;finish(o);return tag(o,reg,limb)
def cyl(r1,r2,a,b,seg=10,reg="coat",limb=0,cap=True):
    seg=QS(seg)
    a=Vector(a);b=Vector(b);d=b-a;L=d.length
    bpy.ops.mesh.primitive_cone_add(vertices=seg,radius1=r1,radius2=r2,depth=L,location=(a+b)/2,end_fill_type='NGON' if cap else 'NOTHING')
    o=bpy.context.object;o.rotation_mode='QUATERNION';o.rotation_quaternion=Vector((0,0,1)).rotation_difference(d.normalized());finish(o);return tag(o,reg,limb)
def box(sz,loc,reg="coat",limb=0,rot=(0,0,0),bev=0.0):
    bpy.ops.mesh.primitive_cube_add(size=1,location=loc,rotation=rot);o=bpy.context.object;o.scale=sz
    finish(o,smooth=False)
    if bev>0:
        m=o.modifiers.new("b","BEVEL");m.width=bev;m.segments=2;bpy.context.view_layer.objects.active=o;bpy.ops.object.modifier_apply(modifier="b")
        for p in o.data.polygons:p.use_smooth=True
    return tag(o,reg,limb)
def torus(R1,r,loc,rot=(0,0,0),reg="lite",arc=None,seg=16):
    seg=QS(seg)
    bpy.ops.mesh.primitive_torus_add(major_radius=R1,minor_radius=r,major_segments=seg,minor_segments=4,location=loc,rotation=rot)
    o=bpy.context.object;finish(o);return tag(o,reg,0)

def tube(pts,rads,reg="coat",limb=0,seg=12,ell=1.0,caps=True,side=None):
    """Röhre entlang Polylinie, Radius je Punkt, elliptisch (ell = Tiefe/Breite)."""
    seg=QS(seg)
    bm=bmesh.new();P=[Vector(p) for p in pts];rings=[]
    for i,p in enumerate(P):
        d=(P[min(i+1,len(P)-1)]-P[max(i-1,0)]).normalized()
        up=Vector((0,0,1)) if abs(d.z)<.9 else Vector((1,0,0))
        a=d.cross(up).normalized();b=d.cross(a).normalized()
        if side is not None:a=Vector(side);b=d.cross(a).normalized()
        r=rads[i];ring=[]
        for k in range(seg):
            t=k/seg*6.28318;ring.append(bm.verts.new(p+a*math.cos(t)*r+b*math.sin(t)*r*ell))
        rings.append(ring)
    for i in range(len(rings)-1):
        A,B=rings[i],rings[i+1]
        for k in range(seg):bm.faces.new((A[k],A[(k+1)%seg],B[(k+1)%seg],B[k]))
    if caps:
        bm.faces.new(list(reversed(rings[0])));bm.faces.new(rings[-1])
    bmesh.ops.recalc_face_normals(bm,faces=bm.faces[:])
    me=bpy.data.meshes.new("t");bm.to_mesh(me);bm.free();o=bpy.data.objects.new("t",me);bpy.context.collection.objects.link(o)
    for p in me.polygons:p.use_smooth=True
    return tag(o,reg,limb)
# ---------------- Körper ----------------
HIP=.93;SH=1.44
def legs(era,mounted=False):
    for s,lt in((1,1),(-1,2)):
        y=.1*s
        if mounted:
            # Reiter: Oberschenkel nach vorn/außen, Unterschenkel nach unten
            cyl(.085,.07,(0,y,HIP),(.32,y*2.3,HIP-.12),reg="pants" if era!="ant" else "skin",limb=0)
            cyl(.06,.045,(.32,y*2.3,HIP-.12),(.28,y*2.4,HIP-.55),reg="boot" if era!="ant" else "skin",limb=0)
            box((.2,.08,.07),(.34,y*2.4,HIP-.58),reg="boot",bev=.02);continue
        th="skin" if era=="ant" else "pants"
        tube([(0,y,HIP+.02),(.01,y*1.03,.72),(.022,y*1.05,.5)],[.105,.085,.066],reg=th,limb=lt)
        shin="bronze" if era=="ant" else ("boot" if era in("e17","med","w1","w2") else ("dark" if era in("e18",) else "pants"))
        tube([(.022,y*1.05,.5),(.0,y*1.05,.32),(-.005,y*1.05,.1)],[.066,.062,.046],reg=shin,limb=lt)
        if era=="e19":cyl(.055,.05,(0,y*1.05,.32),(0,y*1.05,.08),reg="dark",limb=lt)
        sph(.06,(.06,y*1.05,.05),sc=(2.1,.82,.8),reg="boot",limb=lt,seg=12,ring=8)
def arms(pose,era):
    sl="mail" if era=="med" else "coat"
    for s,lt in((1,3),(-1,4)):
        y=.245*s
        y=.215*s
        sph(.075,(0,y,SH-.025),sc=(1,1,.85),reg=sl,limb=lt if pose=="down" else 0,seg=10,ring=6)
        if pose=="down":
            tube([(0,y,SH-.01),(.01,y*1.06,1.28),(.02,y*1.08,1.15)],[.072,.064,.056],reg=sl,limb=lt)
            tube([(.02,y*1.08,1.15),(.04,y*1.07,1.03),(.06,y*1.05,.9)],[.056,.05,.042],reg=sl if era!="ant" else "skin",limb=lt)
            cyl(.052,.052,(.055,y*1.04,.95),(.062,y*1.04,.9),reg="lite",limb=lt)
            sph(.045,(.07,y*1.03,.86),sc=(1,.8,1.25),reg="skin",limb=lt,seg=10,ring=8)
            tube([(.09,y*1.0,.89),(.11,y*.97,.86)],[.016,.013],reg="skin",limb=lt,seg=6)
        else:
            # Waffe vorn mit beiden Händen
            hy=.09*s
            tube([(0,y,SH-.01),(.09,y*.95,1.3),(.18,y*.8,1.24)],[.072,.064,.056],reg=sl)
            tube([(.18,y*.8,1.24),(.28,(y*.8+hy)/2,1.25),(.38,hy,1.26)],[.056,.05,.042],reg=sl if era!="ant" else "skin")
            sph(.046,(.41,hy,1.26),sc=(1.2,.9,.9),reg="skin",seg=8,ring=6)
def torso(era):
    tube([(0,0,HIP-.06),(0,0,HIP+.02),(0,0,1.05),(.005,0,1.18),(.01,0,1.32),(0,0,1.43),(-.005,0,1.5)],[.15,.19,.165,.18,.205,.2,.1],reg="coat",seg=14,ell=.68,side=(0,1,0))
    tube([(0,0,HIP-.1),(0,0,HIP-.04),(0,0,HIP+.02)],[.13,.175,.19],reg="coat" if era in("ant","med") else "pants",seg=14,ell=.7,side=(0,1,0))
    cyl(.056,.062,(0,0,1.5),(0,0,1.6),reg="skin")
    sph(.118,(.005,0,1.71),sc=(1.0,.9,1.12),reg="skin",seg=18,ring=12)
    for s_ in(1,-1):
        sph(.016,(.103,.042*s_,1.735),sc=(.6,1,.8),reg="dark",seg=6,ring=4)                 # Augen
        box((.02,.045,.012),(.108,.045*s_,1.765),reg="hair",rot=(0,0,0))                   # Brauen
    tube([(.1,0,1.645),(.108,0,1.64)],[.035,.03],reg="skin",seg=8)                          # Mund/Kinn
    if era in("ant","med"):tube([(.06,0,1.66),(.1,0,1.62),(.085,0,1.575)],[.085,.07,.035],reg="hair",seg=10,ell=.8,side=(0,1,0))  # Bart
    if era in("e18","e19","w1"):box((.015,.07,.014),(.118,0,1.66),reg="hair")                    # Schnurrbart
    sph(.03,(.115,0,1.69),sc=(1.2,.8,1.1),reg="skin",seg=6,ring=4)   # Nase
    for s in(1,-1):sph(.025,(-.005,.105*s,1.70),sc=(.6,.5,1),reg="skin",seg=6,ring=4)
    sph(.12,(-.015,0,1.75),sc=(1.0,.92,.8),reg="hair",seg=12,ring=6)
    belt="dark"
    if era=="ant":
        tube([(0,0,1.02),(.005,0,1.18),(.012,0,1.32),(0,0,1.44)],[.172,.19,.215,.205],reg="bronze",seg=14,ell=.7,side=(0,1,0))   # Muskelpanzer
        cyl(.22,.27,(0,0,1.0),(0,0,.7),seg=16,reg="coat",cap=False)              # Tunika
        for i in range(12):                                                       # Pteryges
            a=i/12*6.283;box((.05,.09,.2),(math.cos(a)*.215,math.sin(a)*.215,.92),reg="lite",rot=(0,0,a))
        belt="bronze"
    elif era=="med":
        tube([(0,0,.74),(0,0,.62),(0,0,.52)],[.235,.248,.255],reg="mail",seg=18,ell=.74,side=(0,1,0),caps=False)   # Kettenhemd-Saum
        tube([(-.005,0,1.47),(0,0,1.38),(.008,0,1.22),(.004,0,1.02),(0,0,.86),(0,0,.66)],[.16,.215,.2,.2,.245,.265],reg="coat",seg=20,ell=.7,side=(0,1,0),caps=False)  # Waffenrock (Surcot)
        box((.02,.05,.26),(.152,0,1.18),reg="lite",bev=.004);box((.02,.2,.05),(.152,0,1.24),reg="lite",bev=.004)    # Kreuz/Wappen
        box((.02,.05,.26),(-.152,0,1.18),reg="lite",bev=.004);box((.02,.2,.05),(-.152,0,1.24),reg="lite",bev=.004)
        tube([(0,0,1.47),(0,0,1.54),(0,0,1.6)],[.13,.09,.085],reg="mail",seg=14,caps=False)                       # Kettenhaube am Hals
    elif era in("w1","w2"):
        cyl(.215,.235,(0,0,1.03),(0,0,.8),seg=16,reg="coat",cap=False)
        tube([(0,0,1.44),(0,0,1.5),(0,0,1.54)],[.11,.075,.07],reg="coat",seg=12,caps=False)
        for s in(1,-1):
            box((.07,.09,.08),(.2,.12*s,1.0),reg="dark",bev=.012);box((.07,.07,.07),(.19,.05*s,1.0),reg="dark",bev=.012)
            box((.02,.08,.09),(.205,.1*s,1.3),reg="coat",bev=.008)
        box((.06,.16,.14),(-.17,.13,.9),reg="pants",bev=.02)
        if era=="w2":cyl(.045,.045,(-.2,-.08,.98),(-.2,-.08,.74),seg=10,reg="shield")
        else:box((.1,.26,.24),(-.25,0,1.24),reg="horse",bev=.03)
        for s in(1,-1):box((.03,.03,.6),(.18,.06*s,1.2),reg="dark",rot=(.3*s,0,0))
    elif era=="e17":
        cyl(.22,.25,(0,0,1.02),(0,0,.82),seg=16,reg="coat",cap=False)
        box((.03,.06,.62),(.17,.0,1.15),reg="lite",rot=(.75,0,0));               # Schärpe
    else:
        # Rock mit Schößen, Aufschläge
        for s in(1,-1):box((.05,.13,.45),(-.15,.08*s,.82),reg="coat",rot=(0,.12,0),bev=.01)
        for s in(1,-1):box((.025,.07,.32),(.205,.07*s,1.28),reg="lite",rot=(0,0,0))
        if era=="e18":box((.03,.12,.25),(.2,0,1.02),reg="white")
        for s in(1,-1):box((.03,.055,.75),(.19,0,1.18),reg="white",rot=(.62*s,0,0)) # Kreuzbandeliere
        for s in(1,-1):box((.03,.055,.75),(-.19,0,1.18),reg="white",rot=(-.62*s,0,0))
        if era=="e19":box((.12,.3,.3),(-.24,0,1.25),reg="horse",bev=.035);cyl(.06,.06,(-.26,-.19,1.46),(-.26,.19,1.46),reg="cloth")
    torus(.2,.025,(0,0,HIP+.07),reg=belt,seg=18)
def whelm(hm):
    if hm=="pick":
        tube([(0,0,1.69),(0,0,1.78),(-.005,0,1.86),(-.01,0,1.9)],[.13,.135,.105,.06],reg="dark",seg=16,ell=1.08,side=(0,1,0))
        box((.18,.26,.012),(.06,0,1.705),reg="dark",rot=(0,-.25,0));cyl(.022,.012,(-.01,0,1.9),(-.01,0,2.02),seg=8,reg="gold");sph(.018,(-.01,0,2.025),reg="gold",seg=6,ring=4)
        box((.01,.08,.09),(.135,0,1.79),reg="gold")
    elif hm=="brod":
        cyl(.21,.2,(0,0,1.755),(0,0,1.77),seg=20,reg="shield");tube([(0,0,1.76),(0,0,1.82),(0,0,1.86)],[.13,.12,.07],reg="shield",seg=16)
    elif hm=="adr":
        tube([(0,0,1.71),(0,0,1.79),(0,0,1.85),(0,0,1.875)],[.135,.13,.1,.04],reg="shield",seg=16,ell=1.1,side=(0,1,0))
        box((.3,.02,.04),(0,0,1.88),reg="shield",bev=.01);box((.09,.2,.012),(.15,0,1.73),reg="shield",rot=(0,-.3,0));box((.08,.2,.012),(-.15,0,1.72),reg="shield",rot=(0,.4,0))
    elif hm=="stahl":
        tube([(-.01,0,1.65),(0,0,1.69),(0,0,1.76),(0,0,1.82),(0,0,1.855),(0,0,1.87)],[.15,.132,.128,.112,.08,.03],reg="shield",seg=18,ell=1.08,side=(0,1,0),caps=False)
        tube([(0,0,1.855),(0,0,1.875)],[.08,.01],reg="shield",seg=18)
        box((.05,.22,.02),(.12,0,1.705),reg="shield",rot=(0,-.5,0))
    elif hm=="m1":
        tube([(0,0,1.7),(0,0,1.73),(0,0,1.8),(0,0,1.855),(0,0,1.875)],[.152,.135,.13,.1,.04],reg="shield",seg=18,ell=1.05,side=(0,1,0))
        torus(.15,.011,(0,0,1.7),reg="shield",seg=20)
    elif hm=="ssh":
        tube([(0,0,1.69),(0,0,1.72),(0,0,1.79),(0,0,1.85),(0,0,1.872)],[.143,.132,.128,.095,.03],reg="shield",seg=18,ell=1.05,side=(0,1,0))
    else:
        cyl(.125,.14,(0,0,1.76),(0,0,1.86),seg=16,reg="coat");cyl(.15,.15,(0,0,1.86),(0,0,1.88),seg=16,reg="coat");torus(.128,.012,(0,0,1.775),reg="lite",seg=18)
        box((.1,.2,.01),(.13,0,1.765),reg="dark",rot=(0,-.25,0))
def helmet(era,kind):
    if era=="ant":
        tube([(-.01,0,1.6),(0,0,1.7),(.0,0,1.8),(-.01,0,1.87),(-.02,0,1.895)],[.128,.142,.14,.11,.03],reg="bronze",seg=16,ell=1.08,side=(0,1,0))
        for s in(1,-1):tube([(.05,.112*s,1.72),(.09,.105*s,1.66),(.1,.09*s,1.6)],[.035,.04,.03],reg="bronze",seg=8,ell=.4)
        tube([(-.14,0,1.66),(-.12,0,1.6)],[.11,.12],reg="bronze",seg=12,caps=False)
        cyl(.012,.012,(-.02,0,1.88),(-.02,0,1.93),reg="bronze",seg=6)
        for i in range(9):                                                         # Helmbusch
            a=-1.2+i*.3;box((.07,.035,.11),(math.cos(a+1.57)*.14*-1,0,1.86+math.sin(a+1.57)*.06),reg="lite",rot=(0,a*.6,0))
        box((.3,.03,.07),(-.02,0,1.92),reg="lite",bev=.02)
    elif era=="med":
        tube([(0,0,1.7),(0,0,1.78),(0,0,1.86),(0,0,1.95)],[.138,.132,.09,.012],reg="metal",seg=16)
        torus(.138,.014,(0,0,1.715),reg="bronze",seg=20)
        for i in range(4):a=i/4*6.283;tube([(math.cos(a)*.137,math.sin(a)*.137,1.72),(math.cos(a)*.1,math.sin(a)*.1,1.86),(0,0,1.95)],[.012,.01,.006],reg="bronze",seg=5)
        box((.02,.025,.12),(.13,0,1.66),reg="metal")
        cyl(.13,.16,(0,0,1.64),(0,0,1.5),seg=12,reg="mail",cap=False)            # Kettenhaube
    elif era=="e17":
        cyl(.27,.27,(0,0,1.78),(0,0,1.8),seg=18,reg="dark");cyl(.13,.12,(0,0,1.79),(0,0,1.93),seg=12,reg="dark")
        sph(.06,(-.05,.08,1.92),sc=(2.2,.5,.6),reg="lite",seg=8,ring=6)
    elif era=="e18":
        cyl(.13,.12,(0,0,1.77),(0,0,1.88),seg=12,reg="dark")
        for i in range(3):
            a=i/3*6.283;c_,s_=math.cos(a),math.sin(a);px,py=-s_,c_
            tube([(c_*.15+px*.13,s_*.15+py*.13,1.82),(c_*.19,s_*.19,1.87),(c_*.15-px*.13,s_*.15-py*.13,1.82)],[.03,.04,.03],reg="dark",seg=6,ell=.35)
        box((.01,.25,.012),(.17,0,1.89),reg="white")
    else:
        cyl(.115,.13,(0,0,1.77),(0,0,1.98),seg=18,reg="dark")
        torus(.131,.008,(0,0,1.975),reg="lite",seg=20);torus(.12,.006,(.01,0,1.86),rot=(.0,.25,0),reg="white",seg=16)
        for s_ in(1,-1):tube([(0,.11*s_,1.79),(.05,.11*s_,1.68),(.09,.06*s_,1.6)],[.012,.012,.01],reg="gold",seg=5)
        box((.12,.2,.015),(.1,0,1.78),reg="dark",rot=(0,-.25,0))
        cyl(.024,.03,(.1,0,1.98),(.1,0,2.13),seg=8,reg="lite")
        box((.01,.08,.09),(.13,0,1.88),reg="gold")
def gear(era,kind):
    if kind=="inf":
        if era=="ant":
            bpy.ops.mesh.primitive_cylinder_add(vertices=24,radius=.42,depth=.95,location=(.14,0,1.05),end_fill_type='NOTHING')
            o=bpy.context.object;bm=bmesh.new();bm.from_mesh(o.data)
            for v in list(bm.verts):
                ang=math.atan2(v.co.y,v.co.x)
                if abs(ang)>.75:bm.verts.remove(v)
            bm.to_mesh(o.data);bm.free();o.location=(-.18+.14,.0,1.05);o.rotation_euler=(0,0,0);finish(o)
            sol=o.modifiers.new("s","SOLIDIFY");sol.thickness=.03;bpy.context.view_layer.objects.active=o;bpy.ops.object.modifier_apply(modifier="s")
            o.location.y+=.18;finish(o);tag(o,"shield")
            sph(.07,(.3,.18,1.05),sc=(.5,1,1),reg="bronze")
            cyl(.02,.02,(.0,-.2,1.0),(.08,-.22,.65),reg="dark");cyl(.012,.004,(.08,-.22,.65),(.2,-.25,.3),reg="metal")
        elif era=="med":
            bm=bmesh.new();prof=[(0,.18,1.42),(0,.12,1.47),(0,0,1.49),(0,-.12,1.47),(0,-.18,1.42),(0,-.17,1.2),(0,-.11,.98),(0,0,.72),(0,.11,.98),(0,.17,1.2)]
            vs=[bm.verts.new((x+.3,y+.25,z)) for x,y,z in prof];f=bm.faces.new(vs)
            r=bmesh.ops.extrude_face_region(bm,geom=[f]);bmesh.ops.translate(bm,vec=(.035,0,0),verts=[e for e in r["geom"] if isinstance(e,bmesh.types.BMVert)])
            bmesh.ops.recalc_face_normals(bm,faces=bm.faces[:]);me=bpy.data.meshes.new("k");bm.to_mesh(me);bm.free();o=bpy.data.objects.new("k",me);bpy.context.collection.objects.link(o);tag(o,"shield")
            box((.012,.05,.6),(.338,.25,1.15),reg="lite");box((.012,.26,.05),(.338,.25,1.3),reg="lite")
            cyl(.015,.015,(.05,-.2,.95),(.12,-.24,.4),reg="metal");box((.05,.18,.03),(.04,-.2,.97),reg="dark")
        elif era[0]=="w":
            cyl(.024,.028,(.12,-.22,.8),(.07,-.24,1.86),seg=6,reg="wood")
            cyl(.011,.011,(.07,-.24,1.7),(.065,-.24,1.95),seg=6,reg="metal")
            if era=="w1":cyl(.006,.002,(.065,-.24,1.95),(.06,-.24,2.2),seg=4,reg="metal")
            box((.06,.04,.05),(.1,-.23,1.25),reg="metal")
        else:
            cyl(.025,.03,(.12,-.22,.75),(.06,-.24,2.15),seg=6,reg="wood")              # Muskete
            cyl(.012,.012,(.06,-.24,1.9),(.055,-.24,2.15),seg=6,reg="metal")
            cyl(.006,.002,(.055,-.24,2.15),(.05,-.24,2.45),seg=4,reg="metal")
            box((.12,.1,.09),(-.17,.12,.98),reg="dark")
    elif kind=="pik":
        if era=="ant":
            cyl(.42,.42,(.36,.05,1.25),(.38,.05,1.27),seg=24,reg="shield");torus(.42,.03,(.37,.05,1.26),rot=(0,math.pi/2,0),reg="lite",seg=24)
            sph(.09,(.4,.05,1.26),sc=(.5,1,1),reg="bronze")
        L=5.6 if era in("ant","e17","e18","e19") else 3.6
        cyl(.024,.02,(.75,-.09,1.26),(.75-L*.92,-.09,1.26+L*.4),seg=6,reg="wood")
        cyl(.03,.0,(.75,-.09,1.26),(.98,-.09,1.25),seg=6,reg="metal")
    elif kind=="bow":
        if era[0]=="e":
            cyl(.025,.03,(.6,-.09,1.3),(-.2,-.09,1.18),seg=6,reg="wood");cyl(.01,.01,(.6,-.09,1.31),(.78,-.09,1.33),seg=5,reg="metal")
        else:
            bpy.ops.mesh.primitive_torus_add(major_radius=.55 if era=="med" else .4,minor_radius=.018,major_segments=20,minor_segments=5,location=(.42,.09,1.3),rotation=(math.pi/2,0,0))
            o=bpy.context.object;bm=bmesh.new();bm.from_mesh(o.data)
            for v in list(bm.verts):
                if v.co.x<-.05:bm.verts.remove(v)
            bm.to_mesh(o.data);bm.free();finish(o);tag(o,"wood")
            cyl(.006,.006,(.42,.09,1.3+(.55 if era=="med" else .4)),(.42,.09,1.3-(.55 if era=="med" else .4)),seg=4,reg="white")
            cyl(.06,.05,(-.17,.1,1.55),(-.2,.12,.98),seg=8,reg="dark")
            for i in range(4):cyl(.006,.006,(-.17+i*.01,.1,1.55),(-.15+i*.01,.09,1.72),seg=4,reg="white")
def horse():
    # Rumpf als Röhre entlang x (Schweif -> Brust)
    tube([(-.86,0,1.2),(-.7,0,1.24),(-.45,0,1.22),(-.1,0,1.14),(.25,0,1.16),(.55,0,1.22),(.72,0,1.28)],[.12,.27,.33,.31,.33,.31,.2],reg="horse",seg=18,ell=1.12,side=(0,1,0))
    tube([(.62,0,1.28),(.74,0,1.45),(.84,0,1.62),(.9,0,1.75)],[.22,.17,.13,.11],reg="horse",seg=14,ell=1.25,side=(0,1,0))     # Hals
    tube([(.86,0,1.8),(.96,0,1.77),(1.08,0,1.66),(1.16,0,1.56),(1.2,0,1.52)],[.1,.105,.085,.07,.055],reg="horse",seg=14,ell=1.25,side=(0,1,0))  # Kopf
    for s_ in(1,-1):
        sph(.022,(1.0,.072*s_,1.76),reg="dark",seg=6,ring=4)                                   # Augen
        tube([(.9,.05*s_,1.86),(.89,.06*s_,1.94),(.9,.055*s_,1.99)],[.025,.02,.004],reg="horse",seg=6)   # Ohren
        sph(.015,(1.19,.03*s_,1.53),reg="dark",seg=6,ring=4)                                   # Nüstern
    for i in range(9):                                                                          # Mähne
        t=i/8;x=.66+t*.24;z=1.42+t*.4;box((.07,.035,.15),(x-.05,0,z+.04),reg="mane",rot=(0,-.75,0))
    box((.06,.03,.08),(.94,0,1.89),reg="mane",rot=(0,-.4,0))
    tube([(-.85,0,1.24),(-.95,0,1.12),(-1.0,0,.9),(-.98,0,.7)],[.05,.07,.07,.035],reg="mane",seg=8)  # Schweif
    # Zaumzeug & Zügel
    tube([(1.08,0,1.66),(.96,0,1.79)],[.108,.108],reg="dark",seg=12,caps=False)
    for s_ in(1,-1):tube([(1.12,.06*s_,1.6),(.85,.13*s_,1.55),(.45,.12*s_,1.66)],[.008,.008,.008],reg="dark",seg=4)
    # Sattel, Satteldecke
    tube([(-.32,0,1.43),(-.1,0,1.47),(.12,0,1.47),(.3,0,1.43)],[.36,.37,.37,.35],reg="coat",seg=14,ell=1.0,side=(0,1,0),caps=False)
    box((.66,.8,.025),(0,0,1.33),reg="lite",bev=.01)
    tube([(-.2,0,1.57),(-.12,0,1.53),(.08,0,1.53),(.16,0,1.58)],[.13,.14,.14,.12],reg="dark",seg=12,ell=.5,side=(0,1,0))
    for s_ in(1,-1):cyl(.006,.006,(0,.2*s_,1.5),(0,.24*s_,1.12),reg="dark",seg=4);box((.06,.03,.03),(0,.24*s_,1.1),reg="metal")
    # Beine: Ober-/Unterschenkel mit Gelenk, Fesseln, Hufe
    for (x,z0,front) in((.5,1.08,True),(-.52,1.1,False)):
        for s_ in(1,-1):
            lt=5 if x*s_>0 else 6;y=.16*s_
            if front:pts=[(x,y,z0),(x+.03,y,.8),(x+.02,y,.56),(x,y,.32),(x+.01,y,.16),(x+.04,y,.06)];rr=[.11,.075,.055,.042,.04,.05]
            else:pts=[(x,y,z0),(x-.06,y,.86),(x-.1,y,.62),(x-.04,y,.36),(x-.02,y,.16),(x+.01,y,.06)];rr=[.14,.1,.06,.042,.04,.05]
            tube(pts,rr,reg="horse",limb=lt,seg=10)
            cyl(.056,.064,(pts[-1][0],y,.08),(pts[-1][0]+.01,y,0),seg=10,reg="hoof",limb=lt)
def export(name):
    global PARTS
    bpy.ops.object.select_all(action='DESELECT')
    for o in PARTS:o.select_set(True)
    bpy.context.view_layer.objects.active=PARTS[0];bpy.ops.object.join();o=bpy.context.object
    me=o.data;bm=bmesh.new();bm.from_mesh(me);bmesh.ops.triangulate(bm,faces=bm.faces[:]);bm.to_mesh(me);bm.free()
    reg=[d.value for d in me.attributes["reg"].data];limb=[d.value for d in me.attributes["limb"].data]
    pos=[];[pos.extend((v.co.x,v.co.z,-v.co.y)) for v in me.vertices]
    idx=[];[idx.extend(p.vertices) for p in me.polygons]
    q=struct.pack("<%dh"%len(pos),*[max(-32767,min(32767,round(c*4000))) for c in pos])
    e={"n":len(me.vertices),"t":len(idx)//3,"p":base64.b64encode(q).decode(),"r":base64.b64encode(bytes(reg)).decode(),"l":base64.b64encode(bytes(limb)).decode(),"i":base64.b64encode(struct.pack("<%dH"%len(idx),*idx)).decode()}
    MODELS[name]=e;print(name,e["n"],"verts",e["t"],"tris")
    clear();PARTS=[]
MODELS={}
clear()
for era in("ant","med","e17","e18","e19"):
    for kind in("inf","pik","bow"):
        pose="aim" if kind in("pik","bow") else "down"
        legs(era);torso(era);arms(pose,era);helmet(era,kind);gear(era,kind);export(f"{kind}_{era}")
    # Reiter (ohne Pferd) und Pferd
    legs(era,mounted=True);torso(era);arms("aim",era);helmet(era,"cav")
    cyl(.02,.018,(.4,-.09,1.26),(-.6,-.09,2.7),seg=6,reg="wood") if era in("ant","med") else box((.02,.04,.9),(.35,-.25,1.6),reg="metal",rot=(0,-.4,0))
    export(f"rider_{era}")
# ---------------- Weltkriege ----------------
def xform(i0,M):
    for o in PARTS[i0:]:o.data.transform(M);o.data.update()
def nolimb(i0):
    for o in PARTS[i0:]:
        a=o.data.attributes["limb"]
        for d in a.data:d.value=0
def soldier(era,hm,pose="down"):
    legs(era);torso(era);arms(pose,era);whelm(hm)
def prone(era,hm,x,y):
    i0=len(PARTS);soldier(era,hm,"aim");nolimb(i0)
    M=Matrix.Translation((x,y,.2))@Matrix.Rotation(math.radians(84),4,'Y')@Matrix.Translation((0,0,-1.35))
    xform(i0,M)
def prof(pts,w,reg,y0=0):
    """Profil (x,z) in Y-Richtung extrudiert."""
    bm=bmesh.new();vs=[bm.verts.new((x,y0-w/2,z)) for x,z in pts];f=bm.faces.new(vs)
    r=bmesh.ops.extrude_face_region(bm,geom=[f]);bmesh.ops.translate(bm,vec=(0,w,0),verts=[e for e in r["geom"] if isinstance(e,bmesh.types.BMVert)])
    bmesh.ops.recalc_face_normals(bm,faces=bm.faces[:]);me=bpy.data.meshes.new("p");bm.to_mesh(me);bm.free();o=bpy.data.objects.new("p",me);bpy.context.collection.objects.link(o);return tag(o,reg)
def wheel(x,y,z,r,w,reg="dark",seg=14):
    cyl(r,r,(x,y-w/2,z),(x,y+w/2,z),seg=seg,reg=reg)
def mgw(era):
    if era=="w1":
        box((.55,.14,.16),(1.05,0,.32),reg="dark",bev=.02);cyl(.07,.07,(1.3,0,.34),(1.75,0,.34),seg=12,reg="shield");cyl(.015,.015,(1.75,0,.34),(1.85,0,.34),seg=6,reg="dark")
        for s in(1,-1):box((.7,.04,.04),(1.1,.22*s,.1),reg="dark",rot=(0,.1,0))      # Schlitten
        box((.04,.4,.04),(.8,0,.12),reg="dark");box((.3,.5,.02),(1.35,0,.45),reg="shield",rot=(0,.1,0))
    else:
        box((.7,.08,.11),(1.15,0,.3),reg="dark",bev=.01);cyl(.025,.02,(1.5,0,.31),(1.9,0,.31),seg=8,reg="dark");box((.25,.05,.09),(.75,0,.27),reg="dark")
        for s in(1,-1):cyl(.01,.01,(1.6,0,.3),(1.65,.12*s,.05),seg=4,reg="dark")
    box((.18,.12,.13),(1.0,.45,.08),reg="horse",bev=.01)                                   # Munitionskasten
def fieldgun(era,pak=False):
    R=.38 if pak else .55;W=1.7 if not pak else 1.5
    for s in(1,-1):
        wheel(0,(W/2)*s,R,R,.09,reg="wood" if era=="w1" else "dark",seg=16)
        cyl(R*.25,R*.25,(0,(W/2-.05)*s,R),(0,(W/2+.06)*s,R),seg=8,reg="metal")
    cyl(.05,.05,(0,-W/2,R),(0,W/2,R),seg=8,reg="shield")
    sh=(1.25 if not pak else 1.0)
    prof([(-.05,R*.6),(.05,R*.6),(.15,R+sh),(-.12,R+sh*.92)],W*.85,"shield")             # Schutzschild
    L=2.2 if era=="w1" else 3.0;
    if pak:L=3.2
    cyl(.07,.06,(-.2,0,R+.25),(L,0,R+.3),seg=12,reg="shield")
    if era=="w2":box((.2,.16,.12),(L+.08,0,R+.3),reg="dark",bev=.02)                       # Mündungsbremse
    box((.8,.22,.28),(-.25,0,R+.25),reg="shield",bev=.04)
    for s in(1,-1):cyl(.05,.05,(-.2,.12*s,R),(-2.4,.45*s,.08),seg=8,reg="shield")          # Lafette
def tank(kind):
    hull="shield";trk="hoof";whl="dark"
    if kind=="w1":
        pr=[(-4.0,.3),(-3.2,0),(2.9,0),(4.1,1.3),(3.6,2.5),(-3.2,2.5),(-4.1,1.6)]
        for s in(1,-1):prof(pr,.6,trk,y0=1.35*s)
        prof([(-3.0,.6),(3.2,.6),(3.6,1.8),(-3.0,2.35)],2.1,hull)
        box((6.2,2.2,.25),(0,0,2.45),reg=hull,bev=.05)
        for s in(1,-1):
            box((1.6,.8,1.1),(.3,1.95*s,1.4),reg=hull,bev=.06);cyl(.08,.07,(.9,2.15*s,1.5),(2.0,2.2*s,1.5),seg=8,reg="dark")
            for i in range(9):box((.12,.05,2.2),(-3.4+i*.85,1.67*s,1.25),reg=trk)
        box((.9,.9,.5),(-1.5,0,2.8),reg=hull,bev=.08)
        return
    if kind=="a":     # Panzer IV / Churchill-artig
        for s in(1,-1):
            tube([(-2.9,1.25*s,.55),(2.9,1.25*s,.55)],[.55,.55],reg=trk,seg=14,ell=.42,side=(0,0,1))
            for i in range(8):wheel(-2.3+i*.66,1.25*s+.31*s,.38,.3,.12,reg=whl)
            box((5.3,.06,.55),(0,1.6*s,1.05),reg=hull)                                     # Schürzen
        box((5.6,2.2,1.05),(0,0,1.25),reg=hull,bev=.08)
        prof([(2.2,.75),(2.95,.95),(2.95,1.5),(2.6,1.75)],2.0,hull)
        prof([(-1.3,0),(1.4,0),(1.2,.95),(-1.25,.95)],1.9,hull);[o for o in PARTS][-1].data.transform(Matrix.Translation((0,0,1.78)))
        box((.5,.6,.18),(-.6,0,2.83),reg="dark",bev=.04);cyl(.28,.28,(-.75,0,2.73),(-.75,0,3.0),seg=12,reg=hull)
        cyl(.1,.085,(1.3,0,2.25),(4.6,0,2.25),seg=12,reg=hull);box((.28,.2,.2),(4.65,0,2.25),reg="dark",bev=.03)
        for s in(1,-1):box((.5,.02,.5),(-1.2,1.11*s,1.4),reg="white");box((.36,.025,.36),(-1.2,1.115*s,1.4),reg="dark")
    elif kind=="b":   # T-34
        for s in(1,-1):
            tube([(-2.8,1.25*s,.6),(2.8,1.25*s,.6)],[.6,.6],reg=trk,seg=14,ell=.42,side=(0,0,1))
            for i in range(5):wheel(-2.2+i*1.1,1.25*s+.31*s,.55,.45,.14,reg=whl,seg=18)
        prof([(-3.0,.75),(2.0,.75),(3.1,.9),(1.9,1.75),(-2.6,1.75),(-3.1,1.25)],2.9,hull)
        tube([(-1.4,0,1.75),(-1.2,0,2.25),(.6,0,2.3),(1.1,0,1.95)],[.9,.95,.95,.85],reg=hull,seg=16,ell=.62,side=(0,1,0))
        cyl(.09,.08,(.9,0,2.15),(3.9,0,2.18),seg=12,reg=hull)
        for s in(1,-1):sph(.2,(-.2,.93*s,2.1),sc=(1,.1,1),reg="lite",seg=8,ring=6)
    else:             # Sherman
        for s in(1,-1):
            tube([(-2.6,1.2*s,.5),(2.6,1.2*s,.5)],[.5,.5],reg=trk,seg=14,ell=.45,side=(0,0,1))
            for i in range(3):
                box((.75,.25,.55),(-1.7+i*1.7,1.45*s,.75),reg=whl,bev=.06)
                for j in(-1,1):wheel(-1.7+i*1.7+j*.25,1.45*s,.38,.28,.12,reg=whl)
        prof([(-2.8,.85),(2.2,.85),(3.0,1.0),(2.7,1.7),(1.8,2.25),(-2.8,2.25)],2.5,hull)
        tube([(-1.2,0,2.25),(-1.0,0,2.7),(.5,0,2.75),(.9,0,2.35)],[.85,.9,.9,.8],reg=hull,seg=16,ell=.8,side=(0,1,0))
        cyl(.09,.08,(.8,0,2.55),(3.4,0,2.56),seg=12,reg=hull)
        for s in(1,-1):cyl(.32,.32,(-.6,1.255*s,1.6),(-.6,1.27*s,1.6),seg=16,reg="white")
for era,hms in(("w1",("pick","brod","adr","cap")),("w2",("stahl","brod","m1","ssh","adr"))):
    for hm in hms:
        soldier(era,hm);gear(era,"inf");export(f"inf_{era}_{hm}")
    hm0=hms[0]
    prone(era,hm0,-.2,0);prone(era,hm0,-.5,.55);mgw(era);export(f"mg_{era}")
    i0=len(PARTS);soldier(era,hm0);xform(i0,Matrix.Translation((-2.6,-.9,0)));i0=len(PARTS);soldier(era,hm0);xform(i0,Matrix.Translation((-1.2,1.3,0)));fieldgun(era);export(f"art_{era}")
    legs(era,mounted=True);torso(era);arms("aim",era);whelm("cap");box((.02,.04,.9),(.35,-.25,1.6),reg="metal",rot=(0,-.4,0));export(f"rider_{era}")
i0=len(PARTS);soldier("w2","stahl");xform(i0,Matrix.Translation((-2.4,-.8,0)));fieldgun("w2",pak=True);export("pak_w2")
tank("w1");export("tank_w1")
for k in("a","b","c"):tank(k);export(f"tank_w2{k}")

horse();export("horse")
exec(open(sys.argv[sys.argv.index("--python")+1].replace("build.py","fic.py")).read())
json.dump(MODELS,open(OUT,"w"),separators=(",",":"))
print("OK",sum(len(v["p"])+len(v["i"]) for v in MODELS.values()))
