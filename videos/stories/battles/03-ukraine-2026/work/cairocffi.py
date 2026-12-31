"""Tiny ctypes stand-in for the few cairocffi calls film.py uses (macOS, no package install)."""
import ctypes as ct, glob, os
L=ct.CDLL('/opt/homebrew/lib/libcairo.2.dylib'); D=ct.c_double; V=ct.c_void_p; I=ct.c_int
FORMAT_ARGB32,FORMAT_RGB24=0,1; FONT_SLANT_NORMAL=0; FONT_WEIGHT_NORMAL,FONT_WEIGHT_BOLD=0,1
LINE_CAP_BUTT,LINE_CAP_ROUND=0,1; LINE_JOIN_MITER,LINE_JOIN_ROUND=0,1
def _register():
    CF=ct.CDLL('/System/Library/Frameworks/CoreFoundation.framework/CoreFoundation'); CT=ct.CDLL('/System/Library/Frameworks/CoreText.framework/CoreText')
    CF.CFURLCreateFromFileSystemRepresentation.restype=V; CF.CFURLCreateFromFileSystemRepresentation.argtypes=[V,ct.c_char_p,ct.c_long,ct.c_bool]
    CT.CTFontManagerRegisterFontsForURL.restype=ct.c_bool; CT.CTFontManagerRegisterFontsForURL.argtypes=[V,ct.c_uint32,V]
    for f in glob.glob(os.path.join(os.path.dirname(os.path.abspath(__file__)),'fonts','*.ttf')):
        b=os.path.realpath(f).encode(); u=CF.CFURLCreateFromFileSystemRepresentation(None,b,len(b),False)
        if not CT.CTFontManagerRegisterFontsForURL(u,1,None): print('font not registered',f)   # 1 = this process only
_register()
def _f(n,res,*a):
    f=getattr(L,n); f.restype=res; f.argtypes=list(a); return f
class Ext(ct.Structure): _fields_=[(k,D) for k in('xb','yb','w','h','xa','ya')]
_sfd=_f('cairo_image_surface_create_for_data',V,V,I,I,I,I); _flush=_f('cairo_surface_flush',None,V); _dirty=_f('cairo_surface_mark_dirty',None,V)
_create=_f('cairo_create',V,V); _lin=_f('cairo_pattern_create_linear',V,D,D,D,D); _stop=_f('cairo_pattern_add_color_stop_rgba',None,V,D,D,D,D,D); _pd=_f('cairo_pattern_destroy',None,V)
_status=_f('cairo_status',I,V)
class ImageSurface:
    def __init__(s,p): s.p=p
    @classmethod
    def create_for_data(k,a,fmt,w,h,stride): o=k(_sfd(a.ctypes.data,fmt,w,h,stride)); o.a=a; return o
    def flush(s): _flush(s.p)
    def mark_dirty(s): _dirty(s.p)
class LinearGradient:
    def __init__(s,*a): s.p=_lin(*a)
    def add_color_stop_rgba(s,*a): _stop(s.p,*a)
    def __del__(s): _pd(s.p)
_rad=_f('cairo_pattern_create_radial',V,D,D,D,D,D,D)
class RadialGradient(LinearGradient):
    def __init__(s,*a): s.p=_rad(*a)
_te=_f('cairo_text_extents',None,V,ct.c_char_p,ct.POINTER(Ext)); _sh=_f('cairo_show_text',None,V,ct.c_char_p); _tp=_f('cairo_text_path',None,V,ct.c_char_p); _sel=_f('cairo_select_font_face',None,V,ct.c_char_p,I,I); _dash=_f('cairo_set_dash',None,V,ct.POINTER(D),I,D); _src=_f('cairo_set_source',None,V,V)
class Context:
    def __init__(s,sf): s.p=_create(sf.p); s.sf=sf
    def text_extents(s,t):
        e=Ext(); _te(s.p,t.encode(),ct.byref(e)); return (e.xb,e.yb,e.w,e.h,e.xa,e.ya)
    def show_text(s,t): _sh(s.p,t.encode())
    def text_path(s,t): _tp(s.p,t.encode())
    def select_font_face(s,f,a,b): _sel(s.p,f.encode(),a,b)
    def set_dash(s,d,off=0): _dash(s.p,(D*len(d))(*d) if d else None,len(d),off)
    def set_source(s,g): _src(s.p,g.p)
    def status(s): return _status(s.p)
def _m(n,nd,ni=0):
    f=_f('cairo_'+n,None,V,*([I]*ni if ni else [D]*nd)); setattr(Context,n,lambda s,*a: f(s.p,*a))
for n,k in dict(set_font_size=1,move_to=2,line_to=2,curve_to=6,set_source_rgba=4,set_source_rgb=3,rectangle=4,arc=5,set_line_width=1,fill=0,fill_preserve=0,stroke=0,stroke_preserve=0,new_path=0,new_sub_path=0,close_path=0,save=0,restore=0,clip=0,reset_clip=0,translate=2,scale=2,rotate=1,paint=0,paint_with_alpha=1).items(): _m(n,k)
_m('set_line_cap',0,1); _m('set_line_join',0,1); _m('set_operator',0,1)
