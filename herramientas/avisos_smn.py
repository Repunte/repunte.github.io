"""Guarda en un JSON los últimos avisos a muy corto plazo del SMN para la zona del Delta.

Uso: python3 avisos_smn.py ANTERIOR.json SALIDA.json [FEED.xml]
Fuente: Servicio Meteorológico Nacional, licencia CC BY 4.0. Lo corre .github/workflows/avisos.yml.
Si algo falla, termina con error y no escribe: la app detecta que los datos quedaron viejos.
"""
import html,json,re,sys,unicodedata,urllib.request
import xml.etree.ElementTree as ET
from datetime import datetime,timezone
from email.utils import parsedate_to_datetime
FEED='https://ssl.smn.gob.ar/feeds/CAP/avisocortoplazo/rss_acpCAP.xml'
ZONA=re.compile(r'tigre|san fernando|san isidro|escobar|campana|zarate|vicente lopez|\bdelta\b|islas del ibicuy|rio de la plata|capital federal|ciudad autonoma|\bcaba\b')
def bajar(u):
    with urllib.request.urlopen(urllib.request.Request(u,headers={'User-Agent':'Mozilla/5.0 (compatible; lector RSS)'}),timeout=30) as r:return r.read(3_000_000)
def limpio(t):return re.sub(r'\s+',' ',html.unescape(re.sub(r'<[^>]+>',' ',html.unescape(t or '')))).strip()
def plano(t):return ''.join(c for c in unicodedata.normalize('NFD',t.lower()) if unicodedata.category(c)!='Mn')
def iso(t):
    try:
        try:d=parsedate_to_datetime(t)
        except (TypeError,ValueError):d=datetime.fromisoformat(t.strip().replace('Z','+00:00'))
        return d.astimezone(timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ') if d.tzinfo else None
    except Exception:return None
def hijo(e,n):return next((x.text or '' for x in e.iter() if x.tag.split('}')[-1]==n),'')
def main(ant,sal,feed=None):
    canal=ET.fromstring(open(feed,'rb').read() if feed else bajar(FEED)).find('channel')
    if canal is None:raise SystemExit('El canal del SMN cambió de formato')
    ahora=datetime.now(timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ')
    try:previos=json.load(open(ant))['avisos']
    except Exception:previos=[]
    nuevos,otros=[],0
    for it in canal.findall('item'):
        g=lambda n:limpio(it.findtext(n))
        tit,des,link=g('title'),g('description'),g('link')
        if 'no se han emitido' in plano(des):continue
        area,vence,emit='',None,iso(it.findtext('pubDate') or '')
        if link.startswith('https://ssl.smn.gob.ar/') and link.endswith('.xml'):
            try:
                c=ET.fromstring(bajar(link));area=limpio(' '.join(x.text or '' for x in c.iter() if x.tag.split('}')[-1]=='areaDesc'))
                vence=iso(hijo(c,'expires'));emit=emit or iso(hijo(c,'sent'))
            except Exception as e:print('CAP no leído:',e)
        if not ZONA.search(plano(' '.join((tit,des,area)))):otros+=1;continue
        nuevos.append({'id':g('guid')+'|'+(it.findtext('pubDate') or '')+'|'+tit,'titulo':tit[:200],'texto':des[:900],'emitido':emit or ahora,'vence':vence,'vigente':True})
    ids={a['id'] for a in nuevos}
    todos=nuevos+[{**a,'vigente':False} for a in previos if a['id'] not in ids]
    todos.sort(key=lambda a:(a['vigente'],a['emitido']),reverse=True)
    json.dump({'revisado':ahora,'otras_zonas':otros,'avisos':todos[:3]},open(sal,'w'),ensure_ascii=False,indent=1)
if __name__=='__main__':main(*sys.argv[1:])
