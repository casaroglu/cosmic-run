"""Real app states for the tablet shots: s0 (sky selected), s1 (red tapped), s2 (blue tapped), s3 (wing filled) + swatch/wing positions in css px"""
import json; s=open('app.py').read(); a=s.index("        for i,col in C.items()"); z=s.index("        open('ui/art_done.png'")
new='''        for i,col in C.items(): g.evaluate(J,[col,R[i][1],R[i][2]]); g.wait_for_timeout(40)
        g.wait_for_timeout(1200)
        def sw(col):
            h=[int(col[k:k+2],16) for k in(1,3,5)]
            return g.evaluate("""h=>{const o=[];for(const e of document.querySelectorAll('button,[role=button],[role=option],span,i,div')){const r=e.getBoundingClientRect();if(r.width<14||r.width>60||Math.abs(r.width-r.height)>4||r.top<700)continue;const m=(getComputedStyle(e).backgroundColor.match(/\\\\d+/g)||[]).map(Number);if(m.length>=3&&Math.abs(m[0]-h[0])+Math.abs(m[1]-h[1])+Math.abs(m[2]-h[2])<8)o.push([r.left+r.width/2,r.top+r.height/2,r.width,e.className])}return o}""",h)
        print('red',sw(RD)); print('blue',sw(BL)); out={}
        pick=lambda c:[q for q in sw(c) if q[0]>60][0]
        g.screenshot(path='ui/s0.png'); q=pick(RD); out['red']=q[:2]; g.touchscreen.tap(*q[:2]); g.wait_for_timeout(700); g.screenshot(path='ui/s1.png')
        q=pick(BL); out['blue']=q[:2]; g.touchscreen.tap(*q[:2]); g.wait_for_timeout(700); g.screenshot(path='ui/s2.png')
        v=g.evaluate("()=>{const P=__bhStudio.painter,r=P.canvas.getBoundingClientRect(),v=P.view;return [r.left+v.tx,r.top+v.ty,v.s*P.W,v.s*P.H]}"); w=[v[0]+R[23][1]*v[2],v[1]+R[23][2]*v[3]]; out['wing']=w
        g.touchscreen.tap(*w); 
        for i in range(8): g.wait_for_timeout(30); g.screenshot(path=f'ui/w{i}.png')
        g.wait_for_timeout(1200); g.screenshot(path='ui/s3.png'); json.dump(out,open('ui/pen.json','w')); print(out); b.close()
'''
exec(s[:a]+new+"finally: srv.terminate()\n")
