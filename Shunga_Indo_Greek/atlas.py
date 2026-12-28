# From the Indosphere / Chalukyas PyQGIS desktop workflow
from pathlib import Path as P
from qgis.core import *
from qgis.PyQt.QtCore import QSize
from qgis.PyQt.QtGui import QColor,QFont
from regions import *
import os,json,sys
os.chdir(P(__file__).resolve().parent)
app=QgsApplication([],False);app.initQgis()
def run():
 p=QgsProject();crs=QgsCoordinateReferenceSystem('EPSG:4326');p.setCrs(crs);root=p.layerTreeRoot()
 def layer(file,n,sym,group=root,show=True):
  x=QgsVectorLayer(str(P('geo/'+file+'.geojson').resolve()),n,'ogr');assert x.isValid(),file
  x.renderer().setSymbol(sym);p.addMapLayer(x,False);group.insertLayer(0,x).setItemVisibilityChecked(show);return x
 def ft(g,**props):return dict(type='Feature',properties=props,geometry=json.loads(g.asJson(6)))
 def save(n,rows):
  f=P('geo/'+n+'.geojson')
  if not f.exists() or '--reset' in sys.argv:f.write_text(json.dumps(dict(type='FeatureCollection',features=rows),ensure_ascii=False),'utf8')
 def fill(col,stroke='#503827',line='solid',w='.65',style='solid'):
  return QgsFillSymbol.createSimple(dict(color=col,outline_color=stroke,outline_style=line,outline_width=w,style=style))
 def line(c,w,st='solid'):return QgsLineSymbol.createSimple(dict(line_color=c,line_width=w,line_style=st))
 def labels(x):
  cfg=QgsPalLayerSettings();cfg.fieldName='name';fmt=QgsTextFormat();fmt.setFont(QFont('Georgia'));fmt.setSize(10);fmt.setColor(QColor('#26221d'))
  buf=QgsTextBufferSettings();buf.setEnabled(True);buf.setSize(.8);buf.setColor(QColor('#f8e9c9'));fmt.setBuffer(buf);cfg.setFormat(fmt);x.setLabeling(QgsVectorLayerSimpleLabeling(cfg));x.setLabelsEnabled(True)
 rel=QgsRasterLayer(str(P('geo/relief.vrt').resolve()),'Natural Earth | engraved relief');assert rel.isValid();p.addMapLayer(rel)
 sea=layer('sea','Coast | NE 10m',fill('#366475','#f4dcaa','solid','1.2'));ocean=next(sea.getFeatures()).geometry()
 pol=root.insertGroup(0,'Political phases | select one')
 layers={};groups=[]
 for n,keys in phases.items():
  group=pol.addGroup(n);groups.append(group);layers[n]=[]
  for key in keys.split():
   power,name,pts,mode=forms[key];col='#'+palette[power]
   g=QgsGeometry.fromPolygonXY([[QgsPointXY(*xy) for xy in pts+[pts[0]]]]).smooth(2,.125).difference(ocean)
   assert g.isGeosValid() and not g.isEmpty(),key
   save(key,[ft(g,name=name,polity=power,evidence=mode,limits='Interpretive envelope, boundaries uncertain')])
   sym=fill(col,'#5e4526' if power=='Shunga' else '#283639','dash' if mode!='core' else 'solid','1.0')
   if mode!='core':
    sym.setOpacity(.47)
    over=fill(col,col,'dash','1.2','b_diagonal' if mode=='contested' else 'f_diagonal')
    x=layer(key,name+' | hatch',over,group);x.setOpacity(.28);layers[n].insert(0,x)
   else:sym.setOpacity(.82)
   x=layer(key,name,sym,group);layers[n].insert(0,x)
  group.setItemVisibilityChecked(n.startswith('04'))
 river=layer('rivers','Natural Earth | watercourses',line('#417a88','.34'));river.setOpacity(.82)
 major=layer('rivers','Principal rivers',line('#216b84','.61'))
 names='Indus Jhelum Chenab Ravi Beas Sutlej Yamuna Ganges Narmada'.split()
 major.setSubsetString('"name" IN ('+','.join(repr(v) for v in names)+')')
 assert {f['name'] for f in major.getFeatures()}==set(names)
 g=root.insertGroup(0,'Movement | proposed links');g.setItemVisibilityChecked(False)
 for k,pts in routes.items():
  save(k,[ft(QgsGeometry.fromPolylineXY([QgsPointXY(*v) for v in pts]),name=k,accuracy='Schematic direction only')])
  layer(k,k,line('#83332c' if k not in ['Embassy','Commerce','Market'] else '#efdcad','1.25','dash'),g)
 save('cities',[ft(QgsGeometry.fromPointXY(QgsPointXY(x,y)),name=k,role=r) for k,(x,y,r) in towns.items()])
 cities=layer('cities','Historic places | see role field',QgsMarkerSymbol.createSimple(dict(name='circle',color='#321e19',outline_color='#ffdfa2',size='3')));labels(cities)
 labels(major)
 p.viewSettings().setDefaultViewExtent(QgsReferencedRectangle(QgsRectangle(61,15,91,40),crs))
 for n in ['Frontier','Successors']:
  if n=='Successors':
   groups[3].setItemVisibilityChecked(False);groups[8].setItemVisibilityChecked(True)
  p.setTitle('Shungas and Indo-Greeks | '+n)
  if '--check' not in sys.argv:assert p.write(str(P(n+'.qgz').resolve()))
  other=QgsProject();assert other.read(str(P(n+'.qgz').resolve()))
  invalid=[v.name() for v in other.mapLayers().values() if not v.isValid()];assert not invalid,invalid
  print(n,other.count(),'layers reopened',flush=True);other.clear()
 if '--check' in sys.argv:return
 major.setLabelsEnabled(False)
 ms=QgsMapSettings();ms.setOutputSize(QSize(4800,4800));ms.setDestinationCrs(crs);ms.setExtent(QgsRectangle(53,-4,103,46));ms.setFlag(QgsMapSettings.Antialiasing,True)
 for n in list(phases):
  if n[:2] in ['11','14','16','17','19','20']:continue
  ms.setLayers([major,river]+layers[n]+[sea,rel])
  task=QgsMapRendererSequentialJob(ms);task.start();task.waitForFinished();assert not task.errors()
  assert task.renderedImage().save('plates/'+n+'.jpg','JPG',96)
  P('plates/'+n+'.jgw').write_text('\n'.join(map(str,[1/96,0,0,-1/96,53+.5/96,46-.5/96])))
  print(n,flush=True)
if __name__=='__main__':
 run();app.exitQgis()
