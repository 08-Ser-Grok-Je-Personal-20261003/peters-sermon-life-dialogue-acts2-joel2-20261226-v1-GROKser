#!/usr/bin/env python3
"""Headless-Chrome QA: overflow, sibling-overlap, broken in-page anchors, contrast in light and dark.
usage: python3 tools/qa.py [--shots] [page ...]"""
import sys, json, os, threading, http.server, socketserver, functools
from pathlib import Path
from playwright.sync_api import sync_playwright
ROOT=Path(__file__).resolve().parent.parent
args=[a for a in sys.argv[1:] if not a.startswith('--')]; shots='--shots' in sys.argv
pages=args or sorted(p.stem for p in ROOT.glob('*.html'))
PORT=int(os.environ.get("QAPORT","8777"))
socketserver.TCPServer.allow_reuse_address=True
class Q(http.server.SimpleHTTPRequestHandler):
    def log_message(self,*a): pass
httpd=socketserver.TCPServer(('127.0.0.1',PORT),functools.partial(Q,directory=str(ROOT)))
threading.Thread(target=httpd.serve_forever,daemon=True).start()
JS_OVERFLOW='''()=>{
 const W=document.documentElement.clientWidth, out={sw:document.documentElement.scrollWidth, iw:window.innerWidth, bad:[], overlaps:[]};
 const inScroll=(el)=>{for(let p=el.parentElement;p;p=p.parentElement){const cs=getComputedStyle(p);if((cs.overflowX==='auto'||cs.overflowX==='scroll')&&p.scrollWidth>p.clientWidth)return true;} return false;};
 document.querySelectorAll('body *').forEach(el=>{
   const r=el.getBoundingClientRect(); if(r.width===0||r.height===0) return;
   const cs=getComputedStyle(el); if(cs.position==='fixed'||cs.visibility==='hidden'||cs.display==='none') return;
   if(el.closest('.toc')&&innerWidth<1024) return; if(el.closest('#menu')) return;
   if(el.closest('svg')&&el.tagName!=='svg') return;
   if(r.right>W+1 && !inScroll(el) && !el.closest('.sparkle')){ if(out.bad.length<12) out.bad.push(el.tagName+'.'+el.className+' '+Math.round(r.right)+' '+(el.textContent||'').trim().slice(0,30)); }
 });
 const sel='.page-body > section, .grid, .flow, .page-head, .hero, .card, .callout, .cbox, .qa, .acro, .timeline, .pagenav, .menu-grid, .badges';
 document.querySelectorAll(sel).forEach(par=>{
   const kids=[...par.children].filter(k=>{const c=getComputedStyle(k);return c.position!=='absolute'&&c.position!=='fixed'&&c.display!=='none'&&c.display!=='inline'&&k.getBoundingClientRect().height>0&&!k.classList.contains('wave')});
   for(let i=0;i<kids.length;i++)for(let j=i+1;j<kids.length;j++){
     const a=kids[i].getBoundingClientRect(),b=kids[j].getBoundingClientRect();
     const ix=Math.min(a.right,b.right)-Math.max(a.left,b.left), iy=Math.min(a.bottom,b.bottom)-Math.max(a.top,b.top);
     if(ix>3&&iy>3&&out.overlaps.length<8) out.overlaps.push(par.tagName+'.'+par.className.toString().slice(0,30)+' : '+kids[i].tagName+'.'+kids[i].className.toString().slice(0,20)+' x '+kids[j].tagName+'.'+kids[j].className.toString().slice(0,20)+' ('+Math.round(ix)+'x'+Math.round(iy)+')');
   }});
 out.clipped=[]; document.querySelectorAll('.card,.callout,.badge,.btn,.tag,.pill,.num,.fc .f,.fc .b').forEach(el=>{const cs=getComputedStyle(el); if(el.scrollWidth>el.clientWidth+2 && cs.overflowX!=='auto' && cs.overflowX!=='scroll' && out.clipped.length<6) out.clipped.push(el.className+' '+el.scrollWidth+'>'+el.clientWidth)});
 out.badanchors=[...document.querySelectorAll('a[href^="#"]')].map(a=>a.getAttribute('href').slice(1)).filter(id=>id&&!document.getElementById(id));
 return out;}'''
JS_CONTRAST='''()=>{
 const parse=(c)=>{
   if(!c||c==='transparent') return null;
   const m=c.match(/rgba?\\((\\d+),\\s*(\\d+),\\s*(\\d+)(?:,\\s*([\\d.]+))?\\)/);
   if(!m) return null;
   const a=m[4]===undefined?1:parseFloat(m[4]);
   return [+m[1],+m[2],+m[3],a];
 };
 const over=(fg,bg)=>{
   const a=fg[3];
   return [fg[0]*a+bg[0]*(1-a), fg[1]*a+bg[1]*(1-a), fg[2]*a+bg[2]*(1-a), 1];
 };
 const gradColor=(img)=>{
   if(!img||img==='none') return null;
   const cols=[...img.matchAll(/rgba?\\((\\d+),\\s*(\\d+),\\s*(\\d+)(?:,\\s*([\\d.]+))?\\)/g)].map(m=>[+m[1],+m[2],+m[3], m[4]===undefined?1:parseFloat(m[4])]);
   if(!cols.length) return null;
   // use the darkest stop so white labels on warm/blue gradients stay honest
   cols.sort((a,b)=>lum(a)-lum(b));
   return cols[0];
 };
 const lum=(rgb)=>{
   const f=(v)=>{v/=255; return v<=0.03928?v/12.92:Math.pow((v+0.055)/1.055,2.4)};
   return 0.2126*f(rgb[0])+0.7152*f(rgb[1])+0.0722*f(rgb[2]);
 };
 const ratio=(a,b)=>{
   const L1=lum(a), L2=lum(b); const hi=Math.max(L1,L2), lo=Math.min(L1,L2);
   return (hi+0.05)/(lo+0.05);
 };
 const bgOf=(el)=>{
   let n=el;
   const stack=[];
   while(n && n.nodeType===1){
     const cs=getComputedStyle(n);
     const g=gradColor(cs.backgroundImage);
     const bg=parse(cs.backgroundColor);
     if(g) stack.push(g[3]<1?g:g);
     else if(bg && bg[3]>0.02) stack.push(bg);
     if((g && g[3]>=0.98) || (bg && bg[3]>=0.98 && !g)) break;
     n=n.parentElement;
   }
   let base=parse(getComputedStyle(document.body).backgroundColor) || [255,255,255,1];
   if(base[3]<1) base=[base[0],base[1],base[2],1];
   for(let i=stack.length-1;i>=0;i--){
     const c=stack[i];
     base=c[3]>=0.98?[c[0],c[1],c[2],1]:over(c, base);
   }
   return base;
 };
 const fails=[];
 const consider=(el, fg, bg, min, label)=>{
   if(!fg||!bg) return;
   const r=ratio(fg,bg);
   if(r<min && fails.length<16) fails.push(label+' '+r.toFixed(2)+'<'+min+' '+(el.textContent||'').trim().slice(0,24));
 };
 document.querySelectorAll('p,li,td,th,h1,h2,h3,h4,a,span,b,small,figcaption,summary,button,label,.badge,.tag,.callout,.card,.cbox,.notes-bottom').forEach(el=>{
   const cs=getComputedStyle(el);
   if(cs.display==='none'||cs.visibility==='hidden'||parseFloat(cs.opacity)<0.4) return;
   if(el.closest('svg')) return;
   const txt=(el.childNodes && [...el.childNodes].some(n=>n.nodeType===3 && n.textContent.trim()));
   if(!txt) return;
   const fg=parse(cs.color); const bg=bgOf(el);
   const fs=parseFloat(cs.fontSize)||16; const fw=parseInt(cs.fontWeight)||400;
   const large=fs>=24 || (fs>=18.66 && fw>=700);
   consider(el, fg, bg, large?3:4.5, el.tagName+'.'+(el.className||'').toString().slice(0,24));
 });
 document.querySelectorAll('svg text').forEach(el=>{
   const fill=el.getAttribute('fill') || getComputedStyle(el).fill;
   let fg=null;
   if(fill && fill.startsWith('#')){
     const h=fill.slice(1); const n=h.length===3?h.split('').map(x=>x+x).join(''):h;
     fg=[parseInt(n.slice(0,2),16),parseInt(n.slice(2,4),16),parseInt(n.slice(4,6),16),1];
   } else fg=parse(fill) || parse(getComputedStyle(el).fill);
   let bg=null;
   const g=el.closest('g.node');
   if(g){ const rect=g.querySelector('rect'); if(rect){ const f=rect.getAttribute('fill'); if(f&&f.startsWith('#')){ const n=f.slice(1); bg=[parseInt(n.slice(0,2),16),parseInt(n.slice(2,4),16),parseInt(n.slice(4,6),16),1]; } } }
   if(!bg){
     const r=el.getBoundingClientRect();
     const hits=document.elementsFromPoint(r.left+r.width/2, r.top+r.height/2);
     for(const h of hits){
       if(h===el || el.contains(h)) continue;
       if(h.tagName==='rect' || h.tagName==='circle'){
         const f=h.getAttribute('fill')||getComputedStyle(h).fill;
         if(f && f.startsWith('#')){ const n=f.slice(1); bg=[parseInt(n.slice(0,2),16),parseInt(n.slice(2,4),16),parseInt(n.slice(4,6),16),1]; break; }
         const p=parse(f); if(p && p[3]>=0.85){ bg=p; break; }
       }
     }
   }
   if(!bg){
     const sea=el.ownerSVGElement && el.ownerSVGElement.querySelector('.sea');
     if(sea){ const f=getComputedStyle(sea).fill; bg=parse(f); }
   }
   if(!bg) bg=bgOf(el.ownerSVGElement||el);
   consider(el, fg, bg, 3.0, 'svg-text');
 });
 return {fails, n:fails.length};
}'''
res={}; fails=0
os.makedirs(ROOT/'reports/screenshots',exist_ok=True)
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
    for pg in pages:
        for w,h in ((375,800),(768,1000),(1280,900)):
            ctx=b.new_context(viewport={'width':w,'height':h},device_scale_factor=1)
            page=ctx.new_page(); errs=[]
            page.on('pageerror',lambda e:errs.append(str(e))); page.on('console',lambda m:errs.append(m.text) if m.type=='error' else None)
            page.goto(f'http://127.0.0.1:{PORT}/{pg}.html',wait_until='load'); page.wait_for_timeout(400)
            page.evaluate("document.querySelectorAll('.reveal').forEach(e=>e.classList.add('in'))")
            for mode in ('light','dark'):
                page.evaluate(f"document.documentElement.setAttribute('data-theme','{mode}')")
                page.add_style_tag(content='*{transition:none!important;animation:none!important}')
                page.wait_for_timeout(40)
                r=page.evaluate(JS_OVERFLOW)
                c=page.evaluate(JS_CONTRAST)
                notes_ok=True
                if pg!='404':
                    notes_ok=page.evaluate("!!document.querySelector('.notes-bottom') && document.querySelector('.notes-bottom')===document.querySelector('.page-body > section:last-of-type, .page-body > .notes-bottom:last-child') || !!document.querySelector('.page-body > .notes-bottom:last-child')")
                    # notes must exist and be the last content block
                    notes_ok=page.evaluate("""()=>{
                      const body=document.querySelector('.page-body');
                      if(!body) return false;
                      const notes=body.querySelector('.notes-bottom');
                      if(!notes) return false;
                      const kids=[...body.children].filter(el=>el.offsetHeight>0);
                      return kids.length && kids[kids.length-1].classList.contains('notes-bottom');
                    }""")
                ok=r['sw']<=r['iw'] and not r['bad'] and not r['overlaps'] and not r['badanchors'] and not r['clipped'] and not errs and not c['fails'] and notes_ok
                key=f'{pg}@{w}{"d" if mode=="dark" else ""}'; res[key]=dict(ok=ok,**r,contrast=c['fails'],notes_ok=notes_ok,errors=errs)
                if not ok: fails+=1; print('FAIL',key,json.dumps({k:v for k,v in res[key].items() if k!='ok'},ensure_ascii=False)[:1100])
                if shots and mode=='light': page.screenshot(path=str(ROOT/f'reports/screenshots/{pg}-{w}.png'),full_page=True)
            ctx.close()
    b.close()
json.dump(res,open(ROOT/'reports/qa.json','w'),ensure_ascii=False,indent=1)
print('pages',len(pages),'checks',len(res),'fails',fails)
httpd.shutdown()
