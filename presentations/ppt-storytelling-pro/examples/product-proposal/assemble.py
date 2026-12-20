from pptx import Presentation
from lxml import etree as E
from zipfile import ZipFile, ZIP_DEFLATED
from pathlib import Path
from uuid import uuid5,NAMESPACE_URL
D=Path(__file__).parent
P='http://schemas.openxmlformats.org/presentationml/2006/main'; A='http://schemas.openxmlformats.org/drawingml/2006/main'; R='http://schemas.openxmlformats.org/officeDocument/2006/relationships'; MC='http://schemas.openxmlformats.org/markup-compatibility/2006'; S='http://schemas.microsoft.com/office/powerpoint/2016/sectionzoom'; Z='http://schemas.microsoft.com/office/powerpoint/2016/slidezoom'; P166='http://schemas.microsoft.com/office/powerpoint/2016/6/main'; P14='http://schemas.microsoft.com/office/powerpoint/2010/main'
Q=lambda ns,tag:f'{{{ns}}}{tag}'
uid=lambda n:'{'+str(uuid5(NAMESPACE_URL,'https://ppt-storytelling-pro.example/multidepth/'+str(n))).upper()+'}'
sections=[('Decision overview',[1,2]),('Opportunity',[3,4]),('Feasibility',[5,6]),('Evidence',[7,8,9]),('Decision',[10])]; section_ids={pages[0]:uid(name) for name,pages in sections}
p=Presentation(D/'demo-base.pptx')
for h in (1,2):
    hub=p.slides[h-1]
    for target in (3,5,7):
        old=next(sh for sh in hub.shapes if sh.name==f'ZOOM_PLACEHOLDER_{target}')
        pic=hub.shapes.add_picture(str(D/'render-base'/f'slide-{target}.png'),old.left,old.top,old.width,old.height);pic.name=f'ZoomTarget_{target}';pic.click_action.target_slide=p.slides[target-1];old._element.getparent().remove(old._element)
p.save(D/'demo-thumbs.pptx')
with ZipFile(D/'demo-thumbs.pptx') as z: files={n:z.read(n) for n in z.namelist()}
pr=E.fromstring(files['ppt/presentation.xml']);ids=[x.get('id') for x in pr.find(Q(P,'sldIdLst'))];ex=pr.find(Q(P,'extLst'))
if ex is None:ex=E.SubElement(pr,Q(P,'extLst'))
ext=E.SubElement(ex,Q(P,'ext'),uri='{521415D9-36F7-43E2-AB2F-B90AF26B5E84}');sl=E.SubElement(ext,Q(P14,'sectionLst'),nsmap={'p14':P14})
for name,pages in sections:
    sec=E.SubElement(sl,Q(P14,'section'),name=name,id=section_ids[pages[0]]);lst=E.SubElement(sec,Q(P14,'sldIdLst'))
    for k in pages:E.SubElement(lst,Q(P14,'sldId'),id=ids[k-1])
files['ppt/presentation.xml']=E.tostring(pr,xml_declaration=True,encoding='UTF-8',standalone=True)
for h in (1,2):
    name=f'ppt/slides/slide{h}.xml';root=E.fromstring(files[name]);tree=root.find('.//'+Q(P,'spTree'))
    ns=Z if h==1 else S; pref='pslz' if h==1 else 'psez';tag='sldZm' if h==1 else 'sectionZm';attr=f'sldId="{ids[2]}"'
    for j,target in enumerate((3,5,7)):
        pic=next(e for e in tree.findall(Q(P,'pic')) if e.find('.//'+Q(P,'cNvPr')).get('name')==f'ZoomTarget_{target}')
        rid=pic.find('.//'+Q(A,'blip')).get(Q(R,'embed'));off=pic.find('.//'+Q(A,'off'));sz=pic.find('.//'+Q(A,'ext'));x,y=off.get('x'),off.get('y');cx,cy=sz.get('cx'),sz.get('cy')
        attr=f'sldId="{ids[target-1]}"' if h==1 else f'sectionId="{section_ids[target]}"'
        xml=f'''<mc:AlternateContent xmlns:mc="{MC}" xmlns:{pref}="{ns}" xmlns:p="{P}" xmlns:a="{A}" xmlns:r="{R}" xmlns:p166="{P166}"><mc:Choice Requires="{pref}"><p:graphicFrame><p:nvGraphicFramePr><p:cNvPr id="{900+j}" name="{'Slide' if h==1 else 'Section'} Zoom {target}"/><p:cNvGraphicFramePr><a:graphicFrameLocks noGrp="1" noChangeAspect="1"/></p:cNvGraphicFramePr><p:nvPr/></p:nvGraphicFramePr><p:xfrm><a:off x="{x}" y="{y}"/><a:ext cx="{cx}" cy="{cy}"/></p:xfrm><a:graphic><a:graphicData uri="{ns}"><{pref}:{tag}><{pref}:{tag}Obj {attr}><{pref}:zmPr id="{uid(f'zoom{h}-{target}')}" transitionDur="650" returnToParent="1"><p166:blipFill><a:blip r:embed="{rid}"/><a:stretch><a:fillRect/></a:stretch></p166:blipFill><p166:spPr><a:xfrm><a:off x="0" y="0"/><a:ext cx="{cx}" cy="{cy}"/></a:xfrm><a:prstGeom prst="rect"><a:avLst/></a:prstGeom><a:ln w="12700"><a:solidFill><a:srgbClr val="C9D4CB"/></a:solidFill></a:ln></p166:spPr></{pref}:zmPr></{pref}:{tag}Obj></{pref}:{tag}></a:graphicData></a:graphic></p:graphicFrame></mc:Choice><mc:Fallback/></mc:AlternateContent>'''
        alt=E.fromstring(xml.encode());i=tree.index(pic);tree.remove(pic);alt.find(Q(MC,'Fallback')).append(pic);tree.insert(i,alt)
    files[name]=E.tostring(root,xml_declaration=True,encoding='UTF-8',standalone=True)
for k in range(1,11):
    name=f'ppt/slides/slide{k}.xml';root=E.fromstring(files[name]);trans=root.find(Q(P,'transition'))
    if trans is None:trans=E.Element(Q(P,'transition'),spd='fast');E.SubElement(trans,Q(P,'fade'));root.append(trans)
    files[name]=E.tostring(root,xml_declaration=True,encoding='UTF-8',standalone=True)
with ZipFile(D/'Fieldwork_Multi_Depth_Proposal.pptx','w',ZIP_DEFLATED) as z:
    for n,b in files.items():z.writestr(n,b)
print('Slide IDs:',ids,'; 5 sections; 3 Slide Zoom; 3 Section Zoom')
