"""示意图：五旬节朝圣者来源；主后约30年耶路撒冷圣殿区。
非比例。文字放在色块内，上下留白，缩到手机宽度时不互相叠压。
色块用足够深的底与白字，亮色与深色主题都保持对比。"""
import html
def esc(s): return html.escape(s)
def lines(txt,x,y,lh=16,anchor='middle',cls='svgt',extra=''):
    parts=txt.split('\n')
    return f'<text x="{x}" y="{y}" text-anchor="{anchor}" class="{cls}" {extra}>'+''.join(
        f'<tspan x="{x}" dy="{0 if i==0 else lh}">{esc(p)}</tspan>' for i,p in enumerate(parts))+'</text>'
def card(x,y,w,h,title,body,fill,tc='#fff',fs=13,lh=16):
    y0=y+22
    t=f'<text x="{x+w/2}" y="{y+16}" text-anchor="middle" font-size="13" font-weight="800" fill="{tc}">{esc(title)}</text>'
    b=lines(body,x+w/2,y0+14,lh,'middle','',f'font-size="{fs}" font-weight="650" fill="{tc}"')
    return f'<g class="node"><rect x="{x}" y="{y}" width="{w}" height="{h}" rx="10" fill="{fill}" stroke="rgba(0,0,0,.18)"/>{t}{b}</g>'

def banner(y, fill, label):
    return f'<g class="node"><rect x="10" y="{y}" width="340" height="36" rx="8" fill="{fill}"/>'+lines(label,180,y+23,16,'middle','','font-size="12.5" font-weight="800" fill="#fff"')+'</g>'
def _stack(o, x, y, w, items, gap=12):
    for h, title, body, fill in items:
        o.append(card(x, y, w, h, title, body, fill, fs=12.5, lh=16))
        y += h + gap
    return y

# Dark fills that keep white labels readable in both themes.
C_JER='#9a3412'; C_EAST='#b45309'; C_NORTH='#1d4e89'; C_SOUTH='#0f6b5c'
C_WEST='#6d28d9'; C_ISLE='#9f1239'; C_OUT='#1e3a5f'; C_GOLD='#a16207'
C_TEMPLE='#9a3412'; C_HOUSE='#1d4e89'; C_CROSS='#7f1d1d'; C_OLIVE='#0f6b5c'
C_CROWD='#b45309'; C_ASK='#9f1239'; C_ANS='#0f6b5c'; C_PROM='#1d4e89'

def pilgrims():
    """徒2:5–11 五旬节朝圣者来源。耶路撒冷居中，来源按方位汇聚。"""
    W,H=360,1680
    o=[f'<svg viewBox="0 0 {W} {H}" role="img" aria-label="非比例示意图：五旬节朝圣者从帕提亚、玛代、小亚细亚、埃及、利比亚、罗马等地汇聚耶路撒冷，并呼应一切在远方的人。">']
    o.append('<rect class="sea" width="360" height="1680" rx="12"/>')
    o.append(banner(10,'#9a3412','五旬节朝圣者来源 · 非比例示意'))
    o.append('<rect x="10" y="56" width="340" height="168" rx="12" fill="var(--glass-strong)" stroke="#9a3412" stroke-width="2"/>')
    o.append(lines('中心 · 耶路撒冷',180,80,16,'middle','svgt','font-size="14" font-weight="800"'))
    o.append(card(22,96,316,108,'五旬节：圣灵浇灌','各人听见乡谈\n讲说神的大作为\n火焰只作记号','#9a3412',fs=12.5,lh=16))
    o.append('<circle cx="48" cy="118" r="9" fill="#ffd666" stroke="#fff" stroke-width="1.5"/>')
    o.append('<path d="M48,112c3 5 6 8 6 12a6 6 0 1 1-12 0c0-4 3-7 6-12z" fill="#fff7d6"/>')
    o.append('<rect x="10" y="240" width="340" height="300" rx="12" fill="var(--glass-strong)" stroke="#b45309" stroke-width="2"/>')
    o.append(lines('东方来源 · 暖金箭头向内',180,264,16,'middle','svgt','font-size="14" font-weight="800"'))
    _stack(o,22,280,316,[
        (88,'帕提亚 · 玛代 · 以拦','东方各地犹太人\n徒2:9\n节后来人要回去','#b45309'),
        (88,'美索不达米亚','两河之间的散居者\n与东方地名并列\n位置只作示意','#a16207'),
        (72,'犹太','名单中的本地听众\n与远方来客同聚','#9a3412'),
    ])
    o.append('<rect x="10" y="556" width="340" height="300" rx="12" fill="var(--glass-strong)" stroke="#1d4e89" stroke-width="2"/>')
    o.append(lines('北方／西北 · 小亚细亚',180,580,16,'middle','svgt','font-size="14" font-weight="800"'))
    _stack(o,22,596,316,[
        (88,'加帕多家 · 本都','小亚细亚北部\n徒2:9\n朝圣者南下耶路撒冷','#1d4e89'),
        (88,'亚细亚 · 弗吕家','小亚细亚西部与内陆\n徒2:9–10\n地名大致示意','#1e3a5f'),
        (72,'旁非利亚','南部沿海一带\n与弗吕家并列','#1d4e89'),
    ])
    o.append('<rect x="10" y="872" width="340" height="220" rx="12" fill="var(--glass-strong)" stroke="#0f6b5c" stroke-width="2"/>')
    o.append(lines('南方／西南 · 非洲',180,896,16,'middle','svgt','font-size="14" font-weight="800"'))
    o.append(card(22,912,316,80,'埃及','南方的犹太人社群\n徒2:10','#0f6b5c',fs=12.5,lh=16))
    o.append(card(22,1004,316,72,'靠近古利奈的利比亚','西南方向\n徒2:10','#115e59',fs=12.5,lh=16))
    o.append('<rect x="10" y="1108" width="340" height="220" rx="12" fill="var(--glass-strong)" stroke="#6d28d9" stroke-width="2"/>')
    o.append(lines('西方与海岛、南方',180,1132,16,'middle','svgt','font-size="14" font-weight="800"'))
    o.append(card(22,1148,316,80,'罗马来的客旅','或是犹太人\n或是进犹太教的人','#6d28d9',fs=12.5,lh=16))
    o.append(card(22,1240,316,72,'克里特 · 阿拉伯','海岛与南方\n徒2:11','#9f1239',fs=12.5,lh=16))
    o.append('<rect x="10" y="1344" width="340" height="250" rx="12" fill="var(--glass-strong)" stroke="#1e3a5f" stroke-width="2" stroke-dasharray="7 5"/>')
    o.append(lines('外圈 · 应许与差遣',180,1368,16,'middle','svgt','font-size="14" font-weight="800"'))
    o.append(card(22,1384,316,88,'一切在远方的人','徒2:39\n应许伸向更远\n虚线只表范围','#1e3a5f',fs=12.5,lh=16))
    o.append(card(22,1484,316,88,'直到地极','徒1:8\n蓝色箭头向外\n福音从耶路撒冷出去','#1d4e89',fs=12.5,lh=16))
    o.append(lines('地名位置大致示意，距离不按比例。',180,1620,16,'middle','svgm','font-size="11.5"'))
    o.append(lines('示意图，不按比例。',180,1642,16,'middle','svgm','font-size="11.5"'))
    o.append('</svg>')
    return ''.join(o)

def jerusalem():
    """主后约30年耶路撒冷圣殿区与五旬节宣讲。地点只作示意。"""
    W,H=360,1560
    o=[f'<svg viewBox="0 0 {W} {H}" role="img" aria-label="非比例示意图：主后约30年耶路撒冷圣殿区、门徒所坐的屋子、各各他、橄榄山，以及五旬节对话。">']
    o.append('<rect class="sea" width="360" height="1560" rx="12"/>')
    o.append(banner(10,'#1d4e89','耶路撒冷圣殿区 · 非比例示意'))
    o.append('<rect x="10" y="56" width="340" height="430" rx="12" fill="var(--glass-strong)" stroke="#9a3412" stroke-width="2"/>')
    o.append(lines('城内与圣殿山',180,80,16,'middle','svgt','font-size="14" font-weight="800"'))
    # schematic walls
    o.append('<rect x="28" y="96" width="304" height="168" rx="18" fill="none" stroke="#9a3412" stroke-width="3"/>')
    o.append(card(40,108,136,68,'圣殿','东侧圣殿山\n位置示意','#9a3412',fs=12,lh=15))
    o.append(card(184,108,136,68,'外邦人院','院宇轮廓\n不画实测','#b45309',fs=12,lh=15))
    o.append(card(40,184,280,68,'所罗门廊（徒3:11）','后来彼得在此讲道\n五旬节聚集点未指定','#1d4e89',fs=12,lh=15))
    o.append(card(22,280,316,88,'门徒所坐的屋子','徒2:2\n位置不详\n图中只作城内示意','#1e3a5f',fs=12.5,lh=16))
    o.append(card(22,380,316,88,'彼得与十一使徒','站起，高声讲道\n徒2:14\n人物为艺术化表现','#9a3412',fs=12.5,lh=16))
    o.append('<rect x="10" y="502" width="340" height="250" rx="12" fill="var(--glass-strong)" stroke="#7f1d1d" stroke-width="2"/>')
    o.append(lines('城外两处记念',180,526,16,'middle','svgt','font-size="14" font-weight="800"'))
    o.append(card(22,542,316,88,'西侧 · 各各他一带','五十多天前\n耶稣被钉十字架\n位置只作示意','#7f1d1d',fs=12.5,lh=16))
    o.append(card(22,642,316,88,'东侧 · 橄榄山','升天（徒1:9–12）\n门徒回耶路撒冷等候\n距离不按比例','#0f6b5c',fs=12.5,lh=16))
    o.append('<rect x="10" y="768" width="340" height="430" rx="12" fill="var(--glass-strong)" stroke="#b45309" stroke-width="2"/>')
    o.append(lines('人群与三句对话',180,792,16,'middle','svgt','font-size="14" font-weight="800"'))
    o.append(card(22,808,316,80,'各国朝圣者聚集','从天下各国来\n听见乡谈，有人讥诮','#b45309',fs=12.5,lh=16))
    o.append(card(22,900,316,80,'「我们当怎样行？」','徒2:37\n扎心之后的迫切问题','#9f1239',fs=12.5,lh=16))
    o.append(card(22,992,316,88,'「你们各人要悔改……」','徒2:38\n赦罪与所赐的圣灵','#0f6b5c',fs=12.5,lh=16))
    o.append(card(22,1092,316,88,'「给你们和你们的儿女……」','徒2:39\n应许伸向远方的人','#1d4e89',fs=12.5,lh=16))
    o.append(lines('五旬节众人聚集的确切地点经文未说明。',180,1488,16,'middle','svgm','font-size="11.5"'))
    o.append(lines('示意图，不按比例；图中位置仅为示意。',180,1510,16,'middle','svgm','font-size="11.5"'))
    o.append('</svg>')
    return ''.join(o)

def mindmap():
    W,H=360,980
    o=[f'<svg viewBox="0 0 {W} {H}" role="img" aria-label="思维导图：彼得的讲道引发一场触及人生问题的对话，从背景到三点，再到闭环。">']
    o.append('<rect class="sea" width="360" height="980" rx="12"/>')
    o.append(card(30,12,300,80,'触及人生的对话','问题 · 回答 · 应许','#9a3412',fs=13,lh=16))
    rows=[
        (108,'#b45309','背景','五旬节、各国朝圣者\n圣灵降临、约珥预言'),
        (222,'#1d4e89','讲道','约珥、诗16、诗110\n耶稣为主、为基督'),
        (336,'#9f1239','一 · 迫切的问题','扎心、当怎样行\n知罪而不辩护'),
        (450,'#0f6b5c','二 · 福音的回答','悔改、奉名受洗\n赦罪、领受圣灵'),
        (564,'#1e3a5f','三 · 慷慨的应许','你们、儿女、远方\n主我们神所召来'),
        (678,'#6d28d9','结果','约三千人受洗\n使徒教训与交接'),
        (792,'#a16207','闭环','救赎历史、圣约\n圣经神学、罪救赎感恩'),
    ]
    prev=92
    for y,c,t,b in rows:
        o.append(f'<path d="M180,{prev} L180,{y}" stroke="{c}" stroke-width="3" opacity=".85"/>')
        o.append(card(30,y,300,100,t,b,c,fs=13,lh=17))
        prev=y+100
    o.append(lines('缩小以后，每行字仍留在色块内。',180,952,16,'middle','svgm','font-size="11.5"'))
    o.append('</svg>')
    return ''.join(o)

def _path(title, steps, color, label):
    W,H=360,48+len(steps)*86
    o=[f'<svg viewBox="0 0 {W} {H}" role="img" aria-label="{esc(label)}">']
    o.append(f'<rect class="sea" width="360" height="{H}" rx="12"/>')
    o.append(lines(title,180,28,16,'middle','svgt','font-size="15" font-weight="800"'))
    for i,t in enumerate(steps):
        y=44+i*86
        o.append(card(40,y,280,70,f'{i+1}',t,color,fs=13,lh=16))
        if i<len(steps)-1:
            o.append(f'<path d="M180,{y+70} L180,{y+86}" stroke="{color}" stroke-width="2.4"/>')
    o.append('</svg>')
    return ''.join(o)

def path_dialogue():
    return _path('对话之路',['圣灵降临','彼得讲道','众人扎心','我们当怎样行？','悔改受洗','赦罪与圣灵','应许给儿女与远方','三千人加入教会'],'#9a3412','流程图：从圣灵降临到三千人加入教会的对话之路。')
def path_history():
    return _path('救赎历史',['巴别分散','亚伯拉罕之约','约珥预言','基督死而复活升天','五旬节浇灌圣灵','万民被召聚'],'#1d4e89','流程图：从巴别分散到万民在基督里被召聚。')
def path_covenant():
    return _path('圣约记号',['创17:7 你和后裔','割礼','徒2:39 你们和儿女','洗礼','父母与教会养育','孩子亲自信靠'],'#0f6b5c','流程图：从亚伯拉罕之约到孩子亲自信靠。')

def loop_redemptive():
    W,H=360,1240
    o=[f'<svg viewBox="0 0 {W} {H}" role="img" aria-label="救赎历史闭环：从巴别、亚伯拉罕之约、约珥预言，到基督、五旬节与万民敬拜。">']
    o.append('<rect class="sea" width="360" height="1240" rx="12"/>')
    o.append(lines('救赎历史闭环',180,28,16,'middle','svgt','font-size="15" font-weight="800"'))
    steps=[
        ('巴别塔','传扬自己的名；言语变乱','#b45309'),
        ('亚伯拉罕之约','万族得福；你和你的后裔','#9a3412'),
        ('西奈与先知','律法；约珥预言圣灵浇灌','#a16207'),
        ('基督','受死、复活、升天','#7f1d1d'),
        ('五旬节','圣灵浇灌；三千人受洗','#9f1239'),
        ('普世教会','撒玛利亚、外邦、地极','#1d4e89'),
        ('新天新地','各国各族站在宝座前','#0f6b5c'),
    ]
    for i,(a,b,c) in enumerate(steps):
        y=44+i*160
        o.append(card(50,y,260,108,a,b,c,fs=13,lh=18))
        if i<len(steps)-1:
            o.append(f'<path d="M180,{y+108} L180,{y+160}" stroke="{c}" stroke-width="2.4" stroke-dasharray="4 3"/>')
    o.append(lines('神在巴别分散的万民，在基督里被召聚。',180,1188,16,'middle','svgm','font-size="11.5"'))
    o.append(lines('应许从后裔扩展到远方的人。',180,1210,16,'middle','svgm','font-size="11.5"'))
    o.append('</svg>')
    return ''.join(o)

def triad():
    W,H=360,460
    o=[f'<svg viewBox="0 0 {W} {H}" role="img" aria-label="罪、救赎、感恩：扎心知罪，领受赦罪与圣灵，在圣约群体中感恩生活。">']
    o.append('<rect class="sea" width="360" height="460" rx="12"/>')
    o.append(lines('罪 — 救赎 — 感恩',180,28,16,'middle','svgt','font-size="15" font-weight="800"'))
    o.append(card(24,46,312,100,'① 罪','听见这话，觉得扎心\n我们当怎样行？\n圣灵借道刺透人心','#9f1239',fs=14,lh=18))
    o.append('<path d="M180,146 L180,166" stroke="#7c2d12" stroke-width="2.4"/>')
    o.append(card(24,166,312,108,'② 救赎','悔改，奉基督的名受洗\n罪得赦，领受圣灵\n不是功德交换','#9a3412',fs=14,lh=18))
    o.append('<path d="M180,274 L180,294" stroke="#7c2d12" stroke-width="2.4"/>')
    o.append(card(24,294,312,108,'③ 感恩','应许给儿女与远方\n恒心遵守使徒教训\n把福音带到远方','#0f6b5c',fs=14,lh=18))
    o.append(lines('次序不能颠倒：先知罪，后领受，再感恩。',180,430,16,'middle','svgm','font-size="12"'))
    o.append('</svg>')
    return ''.join(o)

def compare_map():
    W,H=360,700
    o=[f'<svg viewBox="0 0 {W} {H}" role="img" aria-label="对照图：约珥书2章的应许，在使徒行传2章由彼得宣告应验。">']
    o.append('<rect class="sea" width="360" height="700" rx="12"/>')
    o.append(lines('约珥的应许，五旬节的应验',180,28,16,'middle','svgt','font-size="15" font-weight="800"'))
    o.append(card(20,48,320,78,'同一位施恩的神','求告他名的就必得救','#9a3412',fs=13,lh=16))
    o.append(card(16,146,158,160,'约珥书2章','以后浇灌圣灵\n凡有血气的\n耶和华的日子\n所召的余民','#b45309',fs=12.5,lh=16))
    o.append(card(186,146,158,160,'使徒行传2章','末后的日子\n彼得宣告应验\n耶稣被立为主\n主所召来的','#1d4e89',fs=12.5,lh=16))
    o.append(card(20,326,320,120,'汇合于基督','凡求告主名的就必得救\n奉耶稣基督的名受洗\n耶稣就是旧约的耶和华','#0f6b5c',fs=13,lh=16))
    o.append(card(20,462,320,120,'对话的落点','扎心发问\n悔改领受赦罪与圣灵\n应许给儿女和远方','#9f1239',fs=13,lh=16))
    o.append(lines('两栏并排，字都在色块里面。',180,620,16,'middle','svgm','font-size="11.5"'))
    o.append(lines('这是经文对照，不是把两章压成一句。',180,642,16,'middle','svgm','font-size="11.5"'))
    o.append('</svg>')
    return ''.join(o)

def scenes():
    W,H=360,560
    o=[f'<svg viewBox="0 0 {W} {H}" role="img" aria-label="徒2:37–39三要素：迫切的问题、福音的回答、慷慨的应许。">']
    o.append('<rect class="sea" width="360" height="560" rx="12"/>')
    o.append(lines('对话中的三句话',180,28,16,'middle','svgt','font-size="15" font-weight="800"'))
    o.append(card(24,48,312,100,'① 迫切的问题','徒2:37 扎心\n弟兄们，我们当怎样行？','#9f1239',fs=14,lh=18))
    o.append(card(24,160,312,120,'② 福音的回答','徒2:38 悔改、受洗\n罪得赦，领受圣灵','#0f6b5c',fs=14,lh=18))
    o.append(card(24,292,312,120,'③ 慷慨的应许','徒2:39 你们和儿女\n远方的人，主所召来','#1d4e89',fs=14,lh=18))
    o.append(card(24,424,312,80,'结果','领受他话的人受洗\n那一天约添了三千人','#b45309',fs=13,lh=16))
    o.append(lines('讲道引发对话，对话带来归信。',180,530,16,'middle','svgm','font-size="12"'))
    o.append('</svg>')
    return ''.join(o)

REG={
 'pilgrims':pilgrims,'jerusalem':jerusalem,'mindmap':mindmap,
 'path-dialogue':path_dialogue,'path-history':path_history,'path-covenant':path_covenant,
 'loop-redemptive':loop_redemptive,'triad':triad,'compare':compare_map,'scenes':scenes,
}
CAP={
 'pilgrims':'示意图，不按比例。来源按方位排列，汇向耶路撒冷；外圈虚线表示「一切在远方的人」，向外的方向表示福音直到地极。',
 'jerusalem':'示意图，不按比例。五旬节众人聚集的确切地点经文未说明，图中位置仅为示意。',
 'mindmap':'讲章思维导图。色块上下相接，缩小到手机宽度时文字仍留在色块内。',
 'path-dialogue':'对话之路：圣灵降临，彼得讲道，扎心发问，悔改受洗，应许展开，三千人加入教会。',
 'path-history':'救赎历史：巴别分散，亚伯拉罕之约，约珥预言，基督成全，五旬节，万民被召聚。',
 'path-covenant':'圣约记号：你和后裔，割礼，你们和儿女，洗礼，养育，亲自信靠。',
 'loop-redemptive':'救赎历史闭环。神在巴别分散的万民，在基督里借圣灵被召聚。',
 'triad':'海德堡要理问答的三件事用在本讲：罪、救赎、感恩。',
 'compare':'约珥书2章的应许，在使徒行传2章由彼得宣告应验，并落在这场对话上。',
 'scenes':'徒2:37–39 的三句话，以及第41节的回应。',
}
def render(name):
    name=name.strip(); svg=REG[name]()
    cls='svg-wrap map' if name in ('pilgrims','jerusalem') else 'svg-wrap'
    # 图注与配色说明放在各页最底部的注释说明，不插在图下打断阅读。
    return f'<figure class="{cls}">{svg}</figure>'
