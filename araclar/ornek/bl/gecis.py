import time
def tepe(k):
    # süslerin altındaki yüzey yalnız gölge tutar
    R,z0,h=KAT[k];o=torna('tut',[(0,z0+h),(R-.03,z0+h),(R-.004,z0+h-.02),(R,z0+h-.06),(R,z0+.3)],krema(),128);o.is_shadow_catcher=True;return z0+h
def POR():return mal('porselen',(.93,.93,.94),.16,coat=.6,spec=.6)
REN={'cik':(.045,.014,.006),'kar':(.52,.2,.03),'ahu':(.5,.012,.045)}
def rakam(n,x,y,z,m):
    f=bpy.data.fonts.load(os.path.abspath('rakam.ttf'));c=bpy.data.curves.new('r','FONT');c.body=n;c.font=f;c.size=.94;c.extrude=.045;c.bevel_depth=.024;c.bevel_resolution=5;c.resolution_u=20;c.align_x='CENTER';o=bpy.data.objects.new('r',c);bpy.context.scene.collection.objects.link(o);o.rotation_euler=(math.radians(90),0,0);o.location=(x,y,z);c.materials.append(m);return o
def ciz(g):
    p=g.split('_');yer_() if p[0] in('zemin','golge','dilim','ayak','tabak') else None
    if g=='zemin':
        P=POR();ayak(P);tabak(P,1.62,-1.15)
    elif g=='ayak':ayak(POR())
    elif g=='tabak':tabak(POR(),1.62,-1.15)
    elif p[0]=='golge':
        P=POR();yer=[o for o in bpy.data.objects if o.type=='MESH'];
        for o in (ayak(P),tabak(P,1.62,-1.15)):o.is_shadow_catcher=True
        M=krema()
        for k in p[1]:gizle(kat(k,M))
    elif p[0]=='kat':
        k=p[1][0];M=krema();kat(k,M);a=ayak(POR());gizle([a])
        if k!='A':gizle(kat({'B':'A','C':'B'}[k],M,False))
        if p[1][1]=='2':gizle(kat({'A':'B','B':'C'}[k],M))
    elif p[0]=='akit':
        k=p[1][0];M=krema()
        for o in kat(k,M):o.is_holdout=True
        akit(k,mal('akit',REN[p[2]],.13,.0 if p[2]=='cik' else .25,(1,.4,.2),.05,coat=.7,spec=.5),4)
        if p[1][1]=='2':gizle(kat({'A':'B','B':'C'}[k],M))
    elif p[0]=='sus':
        tepe(p[1])
        if p[2]=='vis':   # vişneler tepeden ışık alır ama tepe görüntüye girmez
            for o in bpy.data.objects:
                if o.name.startswith('tut'):o.is_shadow_catcher=False;o.is_holdout=True
        yer_ver(p[1],p[2])
    elif p[0]=='rakam':
        T=tepe('A');o=rakam(p[1],0,-.1,T-.045,mal('mum',(.94,.94,.94),.28,.5,(1,.85,.7),.08,coat=.4));bpy.context.view_layer.update()
        e=o.evaluated_get(bpy.context.evaluated_depsgraph_get()).to_mesh();W=[o.matrix_world@v.co for v in e.vertices];tz=max(v.z for v in W);X=[v.x for v in W if v.z>tz-.05];x=(min(X)+max(X))/2;c=kure('f',(x,-.1,tz+.03),.0075,mal('fitil',(.05,.04,.03),.8),8,6,(1,1,6))
        from bpy_extras.object_utils import world_to_camera_view as wc
        q=wc(bpy.context.scene,bpy.context.scene.camera,Vector((x,-.1,tz+.07)));r=wc(bpy.context.scene,bpy.context.scene.camera,Vector((0,-.1,T)));print('FITIL',p[1],round(q.x,5),round(1-q.y,5),round(r.x,5),round(1-r.y,5),'gen',round(max(v.x for v in W)-min(v.x for v in W),3),flush=True)
    elif p[0]=='dilim':
        o=tabak(POR(),1.62,-1.15);o.is_shadow_catcher=True;L,S,A=dilim_(p[1],p[2])
    elif p[0]=='dkrem':
        L,S,A=dilim_('van','cil')
        for o in L:o.is_holdout=True
    elif p[0]=='dakit':
        L,S,A=dilim_('van','cil',akit_=p[1])
        for o in L+S:o.is_holdout=True
FIT={};FITX={}
if __name__=='__main__':
    for g in GEC:
        t=time.time();s=sifirla();_K.clear();ciz(g);cek(g);print('BITTI',g,round(time.time()-t,1),flush=True)
