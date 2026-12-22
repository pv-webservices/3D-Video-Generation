# SPDX-License-Identifier: GPL-3.0-or-later
"""Farol • local cast, independent by shot."""
import bpy
from bpy.props import BoolProperty, EnumProperty, PointerProperty, StringProperty
from array import array
from hashlib import sha256
from math import isfinite
from pathlib import Path
from mathutils import Quaternion
import json
import uuid

FACE = ('Pálpebras','Alarme','Tensão','Boca','Cantos','Lágrimas','Contraluz',
        'Aperto','Desânimo','Olhar X','Olhar Z')
ID = 'farol_id'
INST = 'farol_instancia'
PART = 'farol_parte'
REF = 'farol_origem'
VERSION = 'farol_versao'
CONFIG = 'farol_elenco'
_CACHE = {}
GESTOS = {'aberta':'Open','relaxada':'Relaxed','punho':'Fist','pegar':'Grasp',
          'apontar':'Point','bater':'Strike','pinça':'Pinch','dois':'Two fingers'}
LADOS = (('L','Left','Character’s left hand'),
         ('R','Right','Character’s right hand'),
         ('LR','Both','Both hands'))


def jsonfile(path):
    if not path.is_file():
        raise ValueError('Missing file • ' + path.name)
    stat = path.stat()
    rec = _CACHE.get(path)
    if rec is None or rec[:2] != (stat.st_mtime_ns, stat.st_size):
        content = json.loads(path.read_text(encoding='utf-8-sig'))
        _CACHE[path] = (stat.st_mtime_ns,stat.st_size,content)
    return _CACHE[path][2]


def pasta(context):
    value = context.scene.farol_elenco.biblioteca
    pref = context.preferences.addons.get(__package__)
    if not value and pref:
        value = pref.preferences.biblioteca
    if not value:
        raise ValueError('Choose the cast folder.')
    if value.startswith('//') and not bpy.data.filepath:
        raise ValueError('Save the scene or use the full path of the cast folder.')
    path = Path(bpy.path.abspath(value)).expanduser()
    if path.is_file():
        path = path.parent
    if not (path/'catalogo.json').is_file() and (path/'elenco'/'catalogo.json').is_file():
        path = path/'elenco'
    return path.resolve()


def catalog(context):
    path = pasta(context)
    data = jsonfile(path/'catalogo.json')
    actors = {row['id']:row for row in data['atores']}
    if not actors or len(actors)!=len(data['atores']):
        raise ValueError('The catalog requires a unique ID for each character.')
    return path, str(data['versao']), actors


def dados(context):
    lib=jsonfile(pasta(context)/'poses.json')
    if not isinstance(lib.get('poses'),dict) or not isinstance(lib.get('expressoes'),dict):
        raise ValueError('Check out the poses and expressed groups in poses.json.')
    return lib


def arquivo(path, row):
    src = (path/row['arquivo']).resolve()
    if path not in src.parents or src.suffix.lower() != '.blend' or not src.is_file():
        raise ValueError('Check out the character file ' + row['id'] + '.')
    digest = sha256()
    with src.open('rb') as handle:
        for block in iter(lambda:handle.read(1048576), b''):
            digest.update(block)
    checksum=digest.hexdigest()
    esperado=row.get('sha256')
    if esperado is not None and checksum!=str(esperado).lower():
        raise ValueError('File different from hash in the catalog • ' + src.name)
    return src,checksum


def only(seq, msg):
    seq=list(seq)
    if len(seq)!=1:
        raise ValueError(msg)
    return seq[0]


def get_rig(obj):
    if not obj:
        return None
    p=obj
    while p:
        if p.type=='ARMATURE' and p.get(ID):
            return p
        p=p.parent
    for m in obj.modifiers:
        if m.type=='ARMATURE' and m.object and m.object.get(ID):
            return m.object
    for coll in obj.users_collection:
        if coll.get(INST):
            for rig in coll.all_objects:
                if rig.type=='ARMATURE' and rig.get(ID):
                    return rig
    return None


def require_rig(context):
    rig=get_rig(context.active_object)
    if not rig or not rig.get(REF):
        raise ValueError('Select an actor piece inserted by Farol.')
    return rig


def collection(rig):
    key=rig.get(INST)
    return only((c for c in bpy.data.collections if c.get(INST)==key),
                'Coleção ausente ou duplicada. Para criar uma cópia, use Inserir.')


def face(rig, col=None):
    col=col or collection(rig)
    return only((o for o in col.all_objects if o.get('farol_face')==rig[ID]),
                'Controle facial ausente ou duplicado.')


def vec(x):
    return [round(float(k),6) for k in x]


def hashable(x):
    return sha256(json.dumps(x,separators=(',',':'),sort_keys=True).encode()).hexdigest()


def color_key(m):
    if not m:
        return None
    colors=[vec(m.diffuse_color)]
    tree=m.node_tree
    if tree:
        for n in tree.nodes:
            for s in n.inputs:
                if s.type=='RGBA' and not s.is_linked and hasattr(s,'default_value'):
                    colors.append(vec(s.default_value))
            if n.type=='RGB':
                colors.append(vec(n.outputs[0].default_value))
            if n.type=='VALTORGB':
                colors += [vec(e.color) for e in n.color_ramp.elements]
    return hashable(colors)


def signatures(rig, col):
    # Scene positions, look, expressions and rotation of bones are free.
    bones=[(b.name,b.parent.name if b.parent else '',vec(b.head_local),vec(b.tail_local),
            vec(rig.pose.bones[b.name].scale)) for b in rig.data.bones]
    bones.sort()
    colors, shape={},{}
    geo, swatches={},{}
    for ob in col.all_objects:
        i=ob.get(PART)
        if i is None or str(i) in shape:
            raise ValueError('New or duplicate piece in the collection • ' + ob.name)
        index=str(i)
        g=None
        if ob.type=='MESH':
            data=ob.data
            if data not in geo:
                pos=array('f',[0.])*(3*len(data.vertices))
                data.vertices.foreach_get('co',pos)
                geo[data]=(len(data.vertices),len(data.polygons),sha256(pos.tobytes()).hexdigest())
            g=geo[data]
        elif ob.type=='CURVE':
            g=(len(ob.data.splines),round(ob.data.bevel_depth,6))
        parent=ob.parent.get(PART) if ob.parent else None
        shape[index]=(ob.type,parent,g,vec(ob.scale) if ob!=rig else [1,1,1])
        if ob.type in {'MESH','CURVE','FONT'}:
            colorlist=[]
            for slot in ob.material_slots:
                m=slot.material
                if m not in swatches:
                    swatches[m]=color_key(m)
                colorlist.append(swatches[m])
            colors[index]=colorlist
    return {'esqueleto':hashable(bones),'geometria':hashable(shape),'paleta':hashable(colors)}


def verificar(context,rig):
    path,ver,actors=catalog(context)
    col=collection(rig)
    face(rig,col)
    ref=json.loads(rig[REF])
    if rig[ID] not in actors:
        raise ValueError('Absent actor from the chosen catalogue.')
    row=actors[rig[ID]]
    _,digest=arquivo(path,row)
    issues=[]
    if ref['ator']!=rig[ID] or str(rig[VERSION])!=ver or ref['versao']!=ver:
        issues.append('versão')
    if ref['arquivo']!=digest:
        issues.append('arquivo de origem')
    if abs(float(row['altura'])-ref['altura'])>.0001 or any(
        abs(s-t)>.0001 for s,t in zip(ref['escala'],rig.matrix_world.to_scale())):
        issues.append('escala')
    now=signatures(rig,col)
    for k,val in now.items():
        if val!=ref[k]:
            issues.append(k)
    if issues:
        raise ValueError('Revisar ' + ', '.join(issues) + '.')
    return rig[ID]+' • origem, escala, esqueleto, geometria e cores conferidos.'


def inserir(context, actor):
    if context.mode!='OBJECT':
        raise ValueError('Go back to Object mode to insert a character.')
    path,ver,actors=catalog(context)
    if actor not in actors:
        raise ValueError('Missing character from the catalog.')
    row=actors[actor]
    src,digest=arquivo(path,row)
    if src==Path(bpy.data.filepath).resolve():
        raise ValueError('Open the destination scene before entering the character.')
    height=float(row['altura'])
    if not isfinite(height) or height<=0:
        raise ValueError('Invalid height in the catalog.')
    saved={o.as_pointer() for o in bpy.data.objects}
    with bpy.data.libraries.load(str(src),link=False) as (available,target):
        if row['colecao'] not in available.collections:
            raise ValueError('Collection of origin not found • '+row['colecao'])
        target.collections=[row['colecao']]
    col=target.collections[0]
    if not col:
        raise ValueError('Blender couldn\'t load that collection.')
    members=list(col.all_objects)
    try:
        if any(o.as_pointer() in saved for o in members):
            raise ValueError('Blender tried to reuse an existing instance.')
        rig=only((o for o in members if o.type=='ARMATURE' and o.get(ID)==actor),
                 'A coleção precisa de um esqueleto principal com o ID do ator.')
        if rig.parent or str(rig.get(VERSION))!=ver:
            raise ValueError('Check out the actor\'s version and its animation root.')
        ctrl=face(rig,col)
        uid=uuid.uuid4().hex
        col[INST]=uid
        rig[INST]=uid
        for i,o in enumerate(members):
            o[PART]=i
        col.hide_viewport=False
        col.hide_render=False
        context.scene.collection.children.link(col)
        rig.location=context.scene.cursor.location.copy()
        rig.hide_viewport=False
        rig.hide_select=False
        context.view_layer.update()
        rig.hide_set(False)
        ref=signatures(rig,col)
        ref.update(arquivo=digest, ator=actor,versao=ver,altura=height,
                   escala=vec(rig.matrix_world.to_scale()),
                   face={k:float(ctrl[k]) for k in FACE if k in ctrl},
                   locais={b.name:vec(b.location) for b in rig.pose.bones})
        rig[REF]=json.dumps(ref,separators=(',',':'))
        for o in context.selected_objects:
            o.select_set(False)
        rig.select_set(True)
        context.view_layer.objects.active=rig
        return rig
    except Exception:
        # Remove only newly attached objects from this attempt.
        bpy.data.collections.remove(col,do_unlink=True)
        for o in members:
            if o.as_pointer() not in saved:
                bpy.data.objects.remove(o,do_unlink=True)
        raise


def vector(raw,n):
    if not isinstance(raw,(list,tuple)) or len(raw)!=n or not all(isfinite(float(x)) for x in raw):
        raise ValueError('Invalid vector in poses.json.')
    return tuple(map(float,raw))


def apply_pose(context, rig, name):
    info=dados(context)
    if name not in info['poses']:
        raise ValueError('Possession not found • '+name)
    rotations=info['poses'][name]
    offsets=info.get('deslocamentos',{}).get(name,{})
    # The same spin changes the support differently in each height.
    if str(rig.get(VERSION,''))==info.get('versao_apoio'):
        offsets=info.get('apoio_por_ator',{}).get(rig[ID],{}).get(name,offsets)
    ref=json.loads(rig[REF])
    factor=ref['altura']/1.8
    bones=rig.pose.bones
    missing=(set(rotations)|set(offsets))-set(bones.keys())
    if missing:
        raise ValueError('Unknown bones • '+', '.join(sorted(missing)[:4]))
    values=[]
    for bone in bones:
        k=bone.name
        q=Quaternion(vector(rotations.get(k,(1,0,0,0)),4))
        if q.magnitude<1e-7:
            raise ValueError('Invalid rotation • '+k)
        q.normalize()
        if bone.rotation_quaternion.dot(q)<0:
            q.negate()
        delta=vector(offsets.get(k,(0,0,0)),3)
        base=ref['locais'][k]
        values.append((bone,q,[base[i]+factor*delta[i] for i in range(3)]))
    for bone,rotation,loc in values:
        bone.rotation_mode='QUATERNION'
        bone.rotation_quaternion=rotation
        bone.location=loc


def apply_face(context,rig,name):
    presets=dados(context)['expressoes']
    if name not in presets:
        raise ValueError('Expression not found • '+name)
    ctrl=face(rig)
    values=json.loads(rig[REF])['face']
    values.update(presets[name])
    for k,x in values.items():
        if k not in FACE or k not in ctrl or not isfinite(float(x)):
            raise ValueError('Check the facial control • '+k)
    for k,x in values.items():
        ctrl[k]=float(x)
    ctrl.update_tag()


def apply_gesture(rig,name,side):
    if name not in GESTOS or side not in ('L','R','LR'):
        raise ValueError('Choose a gesture and a hand.')
    preset=jsonfile(Path(__file__).with_name('gestos.json'))[name]
    values=[]
    for hand in side:
        # Check the complete set before applying any rotation.
        rotations=preset[hand]
        fingers={f'{digit}.{i:02d}.{hand}' for digit in ('index','middle','ring','pinky','thumb')
                 for i in range(1,4)}
        if set(rotations)!=fingers:
            raise ValueError('Check the bones on gestos.json.')
        for k,raw in rotations.items():
            bone=rig.pose.bones.get(k)
            if not bone:
                raise ValueError('The actor does not have the articulation '+k+'.')
            q=Quaternion(vector(raw,4))
            if q.magnitude<1e-7:
                raise ValueError('Invalid rotation • '+k)
            q.normalize()
            if bone.rotation_quaternion.dot(q)<0:
                q.negate()
            values.append((bone,q))
    for bone,q in values:
        bone.rotation_mode='QUATERNION'
        bone.rotation_quaternion=q
    return [bone for bone,q in values]


def record(context,rig,action,fingers=()):
    frame=context.scene.frame_current
    if action=='GESTURE':
        for bone in fingers:
            bone.keyframe_insert(data_path='rotation_quaternion',frame=frame,group=bone.name)
    if action in {'POSE','ALL'}:
        for bone in rig.pose.bones:
            bone.keyframe_insert(data_path='rotation_quaternion',frame=frame,group=bone.name)
            bone.keyframe_insert(data_path='location',frame=frame,group=bone.name)
    if action in {'FACE','ALL'}:
        ctrl=face(rig)
        for k in FACE:
            if k in ctrl:
                ctrl.keyframe_insert(data_path='["'+k+'"]',frame=frame,group='Expressão')
    if action=='ALL':
        rot={'QUATERNION':'rotation_quaternion','AXIS_ANGLE':'rotation_axis_angle'}.get(rig.rotation_mode,'rotation_euler')
        for k in ('location',rot):
            rig.keyframe_insert(data_path=k,frame=frame,group='Posição em cena')


def run(operator,fn):
    try:
        result=fn()
        if result:
            operator.report({'INFO'},str(result))
        return {'FINISHED'}
    except Exception as e:
        operator.report({'ERROR'},str(e)[:300])
        return {'CANCELLED'}


class FAROL_Preferences(bpy.types.AddonPreferences):
    bl_idname=__package__ or __name__
    biblioteca:StringProperty(name='Default Cast Folder',subtype='DIR_PATH')
    def draw(self,context):
        self.layout.prop(self,'biblioteca')


class FAROL_Settings(bpy.types.PropertyGroup):
    biblioteca:StringProperty(name='Library',subtype='DIR_PATH',
        options={'PATH_SUPPORTS_BLEND_RELATIVE'},
        description='Choose the folder with catalogo.json or the Farol folder')
    animar:BoolProperty(name='Key on apply',default=False,
        description='Save only the pose, expression or fingers changed in the current frame')
    atores:BoolProperty(name='Cast',default=True)
    ativos:BoolProperty(name='In scene',default=False)
    poses:BoolProperty(name='Poses',default=True)
    expressoes:BoolProperty(name='Expressions',default=True)
    gestos:BoolProperty(name='Hand gestures',default=False)
    lado:EnumProperty(name='Hand',items=LADOS,default='LR',options=set())
    detalhe:BoolProperty(name='Facial adjustment',default=False)


class FAROL_OT_inserir(bpy.types.Operator):
    bl_idname='farol.inserir'
    bl_label='Insert into 3D cursor'
    bl_description='Attach an independent copy on the original character scale'
    bl_options={'REGISTER','UNDO'}
    ator:StringProperty(name='Identifier')
    def execute(self,context):
        def op():
            rig=inserir(context,self.ator)
            return 'Inserted • '+rig[ID]
        return run(self,op)


class FAROL_OT_selecionar(bpy.types.Operator):
    bl_idname='farol.selecionar'
    bl_label='Select Skeleton'
    bl_description='Select the skeleton of this instance in Object mode'
    bl_options={'UNDO'}
    instancia:StringProperty()
    @classmethod
    def poll(cls,context):
        return context.mode=='OBJECT'
    def execute(self,context):
        def op():
            rig=only((o for o in context.scene.objects
                      if o.type=='ARMATURE' and o.get(INST)==self.instancia),
                     'Ator ausente ou duplicado. Crie cada cópia pelo Farol.')
            if not rig.visible_get() or rig.hide_select:
                raise ValueError('Enable skeleton selection and visibility on the Outliner.')
            for ob in context.selected_objects:
                ob.select_set(False)
            rig.select_set(True)
            context.view_layer.objects.active=rig
        return run(self,op)


class FAROL_OT_pose(bpy.types.Operator):
    bl_idname='farol.pose'
    bl_label='Apply pose'
    bl_description='Pose the body without altering the expression'
    bl_options={'REGISTER','UNDO'}
    nome:StringProperty(name='Pose')
    animar:BoolProperty(name='Save pose')
    def execute(self,context):
        def op():
            rig=require_rig(context)
            apply_pose(context,rig,self.nome)
            if self.animar:
                record(context,rig,'POSE')
            context.view_layer.update()
        return run(self,op)


class FAROL_OT_expressao(bpy.types.Operator):
    bl_idname='farol.expressao'
    bl_label='Apply Expression'
    bl_description='Change the face without moving the body'
    bl_options={'REGISTER','UNDO'}
    nome:StringProperty(name='Expression')
    animar:BoolProperty(name='Save expression')
    def execute(self,context):
        def op():
            rig=require_rig(context)
            apply_face(context,rig,self.nome)
            if self.animar:
                record(context,rig,'FACE')
            context.view_layer.update()
        return run(self,op)


class FAROL_OT_gesto(bpy.types.Operator):
    bl_idname='farol.gesto'
    bl_label='Apply gesture'
    bl_description='Turn only the fingers of the chosen hand and maintain the orientation of the wrist'
    bl_options={'REGISTER','UNDO'}
    nome:StringProperty(name='Gesture')
    lado:EnumProperty(name='Hand',items=LADOS,default='LR')
    animar:BoolProperty(name='Save gesture')
    def execute(self,context):
        def op():
            rig=require_rig(context)
            fingers=apply_gesture(rig,self.nome,self.lado)
            if self.animar:
                record(context,rig,'GESTURE',fingers)
            context.view_layer.update()
        return run(self,op)


class FAROL_OT_chave(bpy.types.Operator):
    bl_idname='farol.chave'
    bl_label='Key frame'
    bl_description='Create keys for selected actor\'s body, face and position'
    bl_options={'REGISTER','UNDO'}
    def execute(self,context):
        return run(self,lambda:record(context,require_rig(context),'ALL'))


class FAROL_OT_validar(bpy.types.Operator):
    bl_idname='farol.validar'
    bl_label='Check actor'
    bl_description='Checks version, proportions and colors for newly imported copy'
    def execute(self,context):
        return run(self,lambda:verificar(context,require_rig(context)))


class FAROL_OT_previa(bpy.types.Operator):
    bl_idname='farol.previa'
    bl_label='Material preview'
    bl_description='Shows the materials in the current 3D window. For final finish, use the render Cycles'
    @classmethod
    def poll(cls,context):
        return context.area and context.area.type=='VIEW_3D'
    def execute(self,context):
        context.space_data.shading.type='MATERIAL'
        return {'FINISHED'}


def fold(ui,cfg,key):
    box=ui.box()
    expanded=getattr(cfg,key)
    box.prop(cfg,key,icon='TRIA_DOWN' if expanded else 'TRIA_RIGHT',emboss=False)
    return box if expanded else None


class FAROL_PT_elenco(bpy.types.Panel):
    bl_idname='FAROL_PT_elenco'
    bl_label='Farol • Cast'
    bl_space_type='VIEW_3D'
    bl_region_type='UI'
    bl_category='Farol'
    def draw(self,context):
        ui=self.layout
        cfg=context.scene.farol_elenco
        ui.prop(cfg,'biblioteca',text='')
        try:
            path,ver,actors=catalog(context)
            box=fold(ui,cfg,'atores')
            if box:
                box.label(text=f'{len(actors)} characters • v{ver}')
                if context.mode!='OBJECT':
                    box.label(text='To insert, use Object mode.')
                col=box.column(align=True)
                col.enabled=context.mode=='OBJECT'
                for k,row in actors.items():
                    op=col.operator('farol.inserir',text=f"{row['nome']}   ·   {float(row['altura']):.2f} m".replace('.',','),icon='ADD')
                    op.ator=k
            ui.operator('farol.previa',icon='SHADING_TEXTURE')
            rig=get_rig(context.active_object)
            box=fold(ui,cfg,'ativos')
            if box:
                cast=[o for o in context.scene.objects if o.type=='ARMATURE' and o.get(INST)]
                if not cast:
                    box.label(text='No actors inserted.')
                for o in sorted(cast,key=lambda v:v.name):
                    op=box.operator('farol.selecionar',text=o.name,icon='ARMATURE_DATA',depress=(o==rig))
                    op.instancia=o[INST]
            if not rig or not rig.get(REF):
                ui.label(text='Select a part of the actor.')
                return
            ui.separator()
            ui.label(text=rig[ID]+'   ·   '+rig.name,icon='ARMATURE_DATA')
            ui.prop(rig,'show_in_front',text='Armature in front')
            ui.prop(cfg,'animar')
            options=dados(context)
            for key,title in [('poses','pose'),('expressoes','expressao')]:
                box=fold(ui,cfg,key)
                if box:
                    grid=box.grid_flow(columns=2,even_columns=True,align=True)
                    for name in options[key]:
                        op=grid.operator('farol.'+title,text=name)
                        op.nome=name
                        op.animar=cfg.animar
            box=fold(ui,cfg,'gestos')
            if box:
                box.row(align=True).prop(cfg,'lado',expand=True)
                grid=box.grid_flow(columns=2,even_columns=True,align=True)
                for key,title in GESTOS.items():
                    op=grid.operator('farol.gesto',text=title)
                    op.nome=key
                    op.lado=cfg.lado
                    op.animar=cfg.animar
            box=fold(ui,cfg,'detalhe')
            if box:
                ctrl=face(rig)
                for k in FACE:
                    if k in ctrl:
                        box.prop(ctrl,'["'+k+'"]',text=k,slider=True)
            ui.operator('farol.chave',icon='KEY_HLT')
            ui.operator('farol.validar',icon='CHECKMARK')
        except Exception as e:
            ui.label(text=str(e)[:76],icon='INFO')


classes=(FAROL_Preferences,FAROL_Settings,FAROL_OT_inserir,FAROL_OT_pose,FAROL_OT_gesto,
         FAROL_OT_expressao,FAROL_OT_chave,FAROL_OT_selecionar,FAROL_OT_validar,FAROL_OT_previa,FAROL_PT_elenco)


def register():
    for cls in classes:
        bpy.utils.register_class(cls)
    bpy.types.Scene.farol_elenco=PointerProperty(type=FAROL_Settings)


def unregister():
    del bpy.types.Scene.farol_elenco
    for cls in reversed(classes):
        bpy.utils.unregister_class(cls)
    _CACHE.clear()


if __name__=='__main__':
    register()
