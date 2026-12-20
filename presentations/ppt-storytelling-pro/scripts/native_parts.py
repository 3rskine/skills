"""Small native drawing helpers used by the editable examples. Requires python-pptx 1.x."""
from pptx.dml.color import RGBColor
from pptx.enum.shapes import MSO_SHAPE
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR, MSO_AUTO_SIZE
from pptx.oxml.xmlchemy import OxmlElement
from pptx.util import Pt
rgb=RGBColor.from_string
ink='0D2C3C'


def shape(group,name,x,y,w,h,color,kind=MSO_SHAPE.RECTANGLE):
    o=group.shapes.add_shape(kind,Pt(x),Pt(y),Pt(w),Pt(h))
    o.name=name
    o.fill.solid()
    o.fill.fore_color.rgb=rgb(color)
    o.line.fill.background()
    o.shadow.inherit=False
    return o


def alt(obj,desc):
    obj._element.xpath('.//p:cNvPr')[0].set('descr',desc)


def label(s,name,value,x,y,w,h,size,col=ink,bold=False,align='left',latin=False,holder=None):
    o=holder if holder is not None else s.shapes.add_textbox(Pt(x),Pt(y),Pt(w),Pt(h))
    o.name=name
    o.left,o.top,o.width,o.height=Pt(x),Pt(y),Pt(w),Pt(h)
    t=o.text_frame
    t.clear()
    t.word_wrap=False
    t.auto_size=MSO_AUTO_SIZE.NONE
    t.margin_top=t.margin_bottom=t.margin_left=t.margin_right=0
    t.vertical_anchor=MSO_ANCHOR.MIDDLE
    p=t.paragraphs[0]
    p.alignment={'left':PP_ALIGN.LEFT,'right':PP_ALIGN.RIGHT,'center':PP_ALIGN.CENTER}[align]
    p.space_after=p.space_before=Pt(0)
    p.line_spacing=1.0
    run=p.add_run()
    run.text=value
    run.font.name='Arial' if latin else 'Microsoft JhengHei'
    run.font.color.rgb=rgb(col)
    run.font.bold=bold
    run.font.size=Pt(size)
    pr=run._r.get_or_add_rPr()
    pr.set('lang','zh-TW')
    ea=OxmlElement('a:ea')
    ea.set('typeface','Microsoft JhengHei')
    pr.append(ea)
    return o
