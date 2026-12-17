import gen2
I=gen2.I
I['straw']=('<defs><radialGradient id="st1" cx=".36" cy=".34" r=".78"><stop offset="0" stop-color="#FF8A7A"/><stop offset=".5" stop-color="#EE4040"/><stop offset="1" stop-color="#B71E2B"/></radialGradient>'
 '<radialGradient id="st2" cx=".3" cy=".28" r=".35"><stop offset="0" stop-color="#fff" stop-opacity=".7"/><stop offset="1" stop-color="#fff" stop-opacity="0"/></radialGradient>'
 '<linearGradient id="st3" x1="0" y1="1" x2="1" y2="0"><stop offset="0" stop-color="#3F7A36"/><stop offset="1" stop-color="#8CC45A"/></linearGradient></defs>'
 '<path d="M50 28C70 24 88 34 86 52c-2 20-20 38-36 44C34 90 16 72 14 52 12 34 30 24 50 28z" fill="url(#st1)"/>'
 '<ellipse cx="34" cy="44" rx="14" ry="10" fill="url(#st2)" transform="rotate(-25 34 44)"/>'
 +''.join(f'<path d="M{x} {y-2.6}q1.6 2.6 0 5.2q-1.6-2.6 0-5.2z" fill="#FFE08A"/>' for x,y in [(30,52),(42,46),(56,44),(70,48),(24,62),(38,60),(52,58),(66,60),(78,58),(32,74),(46,72),(60,72),(72,70),(42,84),(56,84)])+
 '<path d="M50 30C44 20 32 18 24 22c8 2 14 6 18 10-10 0-18 6-20 12 10-4 20-6 28-6s18 2 28 6c-2-6-10-12-20-12 4-4 10-8 18-10-8-4-20-2-26 8z" fill="url(#st3)"/>'
 '<path d="M50 30c0-8 2-14 6-20" stroke="#3F7A36" stroke-width="4" fill="none" stroke-linecap="round"/>')
I['strawhalf']=('<defs><radialGradient id="sh5" cx=".5" cy=".45" r=".6"><stop offset="0" stop-color="#FFE3DC"/><stop offset=".55" stop-color="#FF9E92"/><stop offset="1" stop-color="#F0605A"/></radialGradient>'
 '<linearGradient id="sh6" x1="0" y1="1" x2="1" y2="0"><stop offset="0" stop-color="#3F7A36"/><stop offset="1" stop-color="#8CC45A"/></linearGradient></defs>'
 '<path d="M50 22C72 20 90 34 88 54c-2 18-20 34-38 40C32 88 14 72 12 54 10 34 28 20 50 22z" fill="#D92B35"/>'
 '<path d="M50 28C68 27 82 38 80 54c-2 15-16 28-30 33C36 82 22 69 20 54 18 38 32 27 50 28z" fill="url(#sh5)"/>'
 '<path d="M50 34c7 14 7 32 0 48c-7-16-7-34 0-48z" fill="#FFF3EE" opacity=".9"/>'
 +''.join(f'<ellipse cx="{x}" cy="{y}" rx="1.6" ry="2.6" fill="#FFE08A" transform="rotate({r} {x} {y})"/>' for x,y,r in [(30,48,-30),(26,60,-15),(32,72,10),(70,48,30),(74,60,15),(68,72,-10)])+
 '<path d="M30 24c6-8 14-10 20-6 6-4 14-2 20 6-8 0-14 2-20 4-6-2-12-4-20-4z" fill="url(#sh6)"/>')
I['bolt']=('<defs><linearGradient id="bo1" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#FFF1C2"/><stop offset=".6" stop-color="#FFC94D"/><stop offset="1" stop-color="#F29A1E"/></linearGradient></defs>'
 '<path d="M58 6L22 56h22L36 94l42-54H54L66 6z" fill="url(#bo1)" stroke="#E58A17" stroke-width="2.5" stroke-linejoin="round"/>'
 '<path d="M56 12L32 50" stroke="#fff" stroke-opacity=".7" stroke-width="3" stroke-linecap="round"/>')
def G(id,stops,kind='radial',attrs='cx=".36" cy=".32" r=".78"'):
    s=''.join(f'<stop offset="{o}" stop-color="{c}"/>' for o,c in stops)
    return f'<radialGradient id="{id}" {attrs}>{s}</radialGradient>' if kind=='radial' else f'<linearGradient id="{id}" {attrs}>{s}</linearGradient>'
HL=lambda id:f'<radialGradient id="{id}" cx=".3" cy=".28" r=".35"><stop offset="0" stop-color="#fff" stop-opacity=".75"/><stop offset="1" stop-color="#fff" stop-opacity="0"/></radialGradient>'
LEAF=lambda id:G(id,[(0,'#3F7A36'),(1,'#8CC45A')],'linear','x1="0" y1="1" x2="1" y2="0"')
# cherry pair
I['cherry']=('<defs>'+G('ch1',[(0,'#FF6F7A'),(.55,'#D21F3C'),(1,'#7E0F25')])+HL('ch2')+LEAF('ch3')+'</defs>'
 '<path d="M38 56C40 34 50 18 66 8M62 60C62 40 64 22 66 8" stroke="#5B3A1E" stroke-width="3" fill="none" stroke-linecap="round"/>'
 '<path d="M66 8c10-4 22 0 26 8-10 4-20 2-26-8z" fill="url(#ch3)"/>'
 '<circle cx="34" cy="70" r="20" fill="url(#ch1)"/><circle cx="64" cy="72" r="20" fill="url(#ch1)"/>'
 '<ellipse cx="27" cy="62" rx="7" ry="5" fill="url(#ch2)"/><ellipse cx="57" cy="64" rx="7" ry="5" fill="url(#ch2)"/>')
# citrus slice (param colors)
def slice_(id,rind,pith,flesh,seg):
    return (f'<circle cx="50" cy="50" r="44" fill="{rind}"/><circle cx="50" cy="50" r="39" fill="{pith}"/><circle cx="50" cy="50" r="35" fill="{flesh}"/>'
     +''.join(f'<path d="M50 50L{50+33*math.cos(i*math.pi/5):.1f} {50+33*math.sin(i*math.pi/5):.1f}" stroke="{pith}" stroke-width="3"/>' for i in range(10))
     +f'<circle cx="50" cy="50" r="4" fill="{pith}"/><ellipse cx="34" cy="30" rx="10" ry="5" fill="#fff" opacity=".35" transform="rotate(-35 34 30)"/>')
import math
I['orangeslice']=slice_('os','#FF7A1A','#FFF1D8','#FFA234','#fff')
I['yuzuslice']=slice_('ys','#F2C21B','#FFF9DA','#FFE15A','#fff')
I['lemonslice']=slice_('ls','#F7D21E','#FFFBE0','#FFEA6A','#fff')
I['yuzu']=('<defs>'+G('yz1',[(0,'#FFF3A0'),(.55,'#F7D33A'),(1,'#D9A514')])+HL('yz2')+LEAF('yz3')+'</defs>'
 '<path d="M50 20C74 18 90 36 88 58c-2 20-18 34-38 34S12 78 12 58C12 36 28 20 50 20z" fill="url(#yz1)"/>'
 +''.join(f'<circle cx="{x}" cy="{y}" r="1.4" fill="#D9A514" opacity=".55"/>' for x,y in [(30,50),(40,40),(58,36),(70,46),(76,62),(64,76),(44,80),(28,68),(50,58),(62,58),(38,62)])+
 '<ellipse cx="34" cy="38" rx="14" ry="9" fill="url(#yz2)" transform="rotate(-25 34 38)"/>'
 '<path d="M50 20c0-6 2-10 4-14" stroke="#5B3A1E" stroke-width="3.5" fill="none" stroke-linecap="round"/>'
 '<path d="M54 12c8-8 22-8 30 0-10 6-22 6-30 0z" fill="url(#yz3)"/>')
I['guava']=('<defs>'+G('gv1',[(0,'#FFD0C8'),(.6,'#FF8C86'),(1,'#F0606A')],'radial','cx=".5" cy=".5" r=".55"')+'</defs>'
 '<ellipse cx="50" cy="52" rx="42" ry="38" fill="#8CC45A"/><ellipse cx="50" cy="52" rx="38" ry="34" fill="#E8F5C8"/><ellipse cx="50" cy="52" rx="34" ry="30" fill="url(#gv1)"/>'
 +''.join(f'<ellipse cx="{50+r*math.cos(t):.1f}" cy="{52+r*.85*math.sin(t):.1f}" rx="1.8" ry="2.6" fill="#FFF1C8" transform="rotate({t*57:.0f} {50+r*math.cos(t):.1f} {52+r*.85*math.sin(t):.1f})"/>' for r in (10,18) for t in [i*0.7 for i in range(9)])+
 '<ellipse cx="34" cy="34" rx="10" ry="5" fill="#fff" opacity=".4" transform="rotate(-30 34 34)"/>')
I['raspberry']=('<defs>'+G('rb1',[(0,'#FF8AA8'),(.6,'#E33A6A'),(1,'#A3173F')])+LEAF('rb3')+'</defs>'
 +''.join(f'<circle cx="{x}" cy="{y}" r="9" fill="url(#rb1)"/><circle cx="{x-3}" cy="{y-3}" r="2.5" fill="#fff" opacity=".45"/>' for x,y in [(50,34),(36,42),(64,42),(30,56),(50,50),(70,56),(38,68),(62,68),(50,80),(50,64)])+
 '<path d="M36 26c6-6 10-6 14-2 4-4 8-4 14 2-6 2-10 2-14 4-4-2-8-2-14-4z" fill="url(#rb3)"/>')
I['melon']=('<defs>'+G('ml1',[(0,'#FFD49A'),(.7,'#FFA55E'),(1,'#FF8A45')],'radial','cx=".5" cy=".2" r=".9"')+'</defs>'
 '<path d="M8 34C30 92 70 92 92 34z" fill="#7EAD4E"/><path d="M13 36C33 84 67 84 87 36z" fill="#D9EBA0"/><path d="M17 36C36 78 64 78 83 36z" fill="url(#ml1)"/>'
 +''.join(f'<ellipse cx="{x}" cy="{y}" rx="1.8" ry="3" fill="#FFF3DC" transform="rotate({r} {x} {y})"/>' for x,y,r in [(40,46,20),(50,50,0),(60,46,-20),(45,58,10),(55,58,-10)])+
 '<path d="M24 40C38 44 62 44 76 40" stroke="#fff" stroke-opacity=".5" stroke-width="3" fill="none" stroke-linecap="round"/>')
I['creamsicle']=('<defs>'+G('cs1',[(0,'#FFE3C4'),(.5,'#FFB066'),(1,'#F58A2E')],'linear','x1="0" y1="0" x2="1" y2="0"')+'</defs>'
 '<rect x="44" y="70" width="12" height="26" rx="6" fill="#E9C48C"/>'
 '<path d="M28 34c0-16 10-26 22-26s22 10 22 26v34c0 4-4 8-8 8H36c-4 0-8-4-8-8z" fill="url(#cs1)"/>'
 '<path d="M36 18c4-4 8-6 14-6" stroke="#fff" stroke-width="4" stroke-linecap="round" opacity=".7"/>'
 '<path d="M28 56c8 6 16-6 22 0s14-6 22 0v12c0 4-4 8-8 8H36c-4 0-8-4-8-8z" fill="#FFF6EA"/>')
I['cottoncandy']=('<defs>'+G('cc1',[(0,'#FFFFFF'),(.5,'#FFC6E2'),(1,'#F59AC8')],'radial','cx=".4" cy=".35" r=".7"')+G('cc2',[(0,'#FFFFFF'),(.5,'#CFE3FF'),(1,'#9CC3F5')],'radial','cx=".4" cy=".35" r=".7"')+'</defs>'
 '<path d="M50 96L44 52h12z" fill="#FFF3E0" stroke="#E9C9A0" stroke-width="1.5"/>'
 '<circle cx="36" cy="38" r="20" fill="url(#cc1)"/><circle cx="64" cy="36" r="20" fill="url(#cc2)"/><circle cx="50" cy="22" r="18" fill="url(#cc1)"/><circle cx="50" cy="48" r="16" fill="url(#cc2)"/>')
I['lychee']=('<defs>'+G('ly1',[(0,'#FF9AA8'),(.6,'#E8506A'),(1,'#B02A48')])+G('ly2',[(0,'#FFFFFF'),(.7,'#F6F1E6'),(1,'#E2D8C2')],'radial','cx=".38" cy=".35" r=".7"')+LEAF('ly3')+'</defs>'
 '<circle cx="40" cy="56" r="28" fill="url(#ly1)"/>'
 +''.join(f'<circle cx="{40+r*math.cos(t):.1f}" cy="{56+r*math.sin(t):.1f}" r="2.2" fill="#9E2140" opacity=".5"/>' for r in (10,20) for t in [i*0.8 for i in range(8)])+
 '<circle cx="66" cy="62" r="22" fill="url(#ly2)"/><ellipse cx="60" cy="54" rx="7" ry="4" fill="#fff" transform="rotate(-30 60 54)"/>'
 '<path d="M40 28c0-8 4-14 10-18" stroke="#5B3A1E" stroke-width="3" fill="none" stroke-linecap="round"/><path d="M48 14c8-6 18-4 22 2-8 4-16 4-22-2z" fill="url(#ly3)"/>')
I['splash']=('<g fill="#fff" opacity=".85"><path d="M50 10C44 26 36 34 36 46a14 14 0 0 0 28 0C64 34 56 26 50 10z"/>'
 '<circle cx="24" cy="66" r="7"/><circle cx="76" cy="64" r="6"/><circle cx="34" cy="86" r="4"/><circle cx="68" cy="84" r="5"/></g>')
I['kiwi']=('<circle cx="50" cy="50" r="44" fill="#8A6A3A"/><circle cx="50" cy="50" r="40" fill="#9CCB4A"/><circle cx="50" cy="50" r="30" fill="#B8DE5E"/>'
 '<ellipse cx="50" cy="50" rx="12" ry="9" fill="#F4F7D8"/>'
 +''.join(f'<ellipse cx="{50+18*math.cos(i*math.pi/9):.1f}" cy="{50+15*math.sin(i*math.pi/9):.1f}" rx="1.5" ry="3" fill="#2E2A1E" transform="rotate({i*20+90} {50+18*math.cos(i*math.pi/9):.1f} {50+15*math.sin(i*math.pi/9):.1f})"/>' for i in range(18))+
 '<ellipse cx="32" cy="28" rx="10" ry="5" fill="#fff" opacity=".35" transform="rotate(-35 32 28)"/>')
I['matchaleaf']=('<defs>'+G('mt1',[(0,'#CFE6A0'),(1,'#5E9A3A')],'linear','x1="0" y1="0" x2="1" y2="1"')+'</defs>'
 '<path d="M50 92C20 70 16 36 50 8c34 28 30 62 0 84z" fill="url(#mt1)"/><path d="M50 90V12" stroke="#EAF5D2" stroke-width="2.5"/>'
 +''.join(f'<path d="M50 {y}l{d*16} -10" stroke="#EAF5D2" stroke-width="1.8" stroke-linecap="round"/>' for y in (30,44,58,72) for d in (-1,1)))
I['lavender']=('<path d="M50 96C50 70 52 40 56 10" stroke="#6E9A55" stroke-width="3" fill="none" stroke-linecap="round"/>'
 +''.join(f'<ellipse cx="{54+ (i%2)*6-3 - i*0.4:.1f}" cy="{14+i*7}" rx="5" ry="7" fill="{["#B79BE0","#9C7AD6","#C7B0EC"][i%3]}" transform="rotate({(-1)**i*25} {54+(i%2)*6-3-i*0.4:.1f} {14+i*7})"/>' for i in range(8))+
 '<path d="M52 70c-10-4-16-12-16-20 8 2 14 8 16 20z" fill="#7FA866"/>')
I['ring']=('<defs>'+G('rg1',[(0,'#5A4038'),(1,'#2E1E18')],'linear','x1="0" y1="0" x2="1" y2="1"')+'</defs>'
 '<circle cx="50" cy="50" r="38" fill="none" stroke="url(#rg1)" stroke-width="7"/>'
 '<rect x="40" y="4" width="20" height="16" rx="6" fill="#F2B8B0"/><rect x="40" y="80" width="20" height="16" rx="6" fill="#F2B8B0"/>'
 '<path d="M24 28a34 34 0 0 1 20-14" stroke="#fff" stroke-opacity=".5" stroke-width="3" fill="none" stroke-linecap="round"/>')
I['cube']=('<path d="M50 14L84 32V68L50 86L16 68V32z" fill="#FFFFFF"/><path d="M50 14L84 32L50 50L16 32z" fill="#F6F3EE"/><path d="M50 50V86L16 68V32z" fill="#E6E0D8"/>'
 '<path d="M30 26l20-10" stroke="#fff" stroke-width="3" stroke-linecap="round"/>')
I['scoop']=('<path d="M14 40c0 22 14 34 32 34s32-12 32-34z" fill="#F1ECE4" stroke="#D9D0C2" stroke-width="2"/>'
 '<ellipse cx="46" cy="40" rx="32" ry="8" fill="#FFFFFF" stroke="#D9D0C2" stroke-width="2"/><path d="M20 38c8-10 44-10 52 0" fill="#FFFFFF"/>'
 '<rect x="76" y="34" width="22" height="9" rx="4.5" fill="#E6E0D8" transform="rotate(-12 76 34)"/>')
