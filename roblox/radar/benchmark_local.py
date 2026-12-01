#!/usr/bin/env python3
"""Referencia para o Brasil: jogos de cultura local em outros mercados (busca por palavras nativas)."""
import json, time, urllib.parse, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import radar
SEM = {
 'Indonésia': ['indonesia','kampung','warung','ojol','angkot','mabar','sekolah','horor','bus simulator indonesia','layangan','mancing','pasar','mudik','sawah','ngojek','futsal indonesia','pocong','truk oleng','gunung','nongkrong'],
 'Filipinas': ['pilipinas','philippines','pinoy','tagalog','barangay','jeepney','sari sari','tindahan','probinsya','eskwela','basketball pinoy','aswang','bahay','palengke','tropa'],
 'Espanhol (LatAm/Espanha)': ['mexico','argentina','colombia','peru','chile','españa','barrio','escuela','ciudad','futbol callejero','vecindad','basta','rancho','tacos','camion','secundaria','pueblo','leyendas','cumbia','policia'],
 'Turquia': ['türkiye','turkiye','türk','mahalle','köy','okul','dolmuş','istanbul','asker','otobüs'],
 'Tailândia': ['thailand','thai','ไทย','โรงเรียน','ผี','หมู่บ้าน','ตลาด'],
 'Vietnã': ['vietnam','việt nam','làng','trường','ma','xe máy','quán'],
 'Mundo árabe': ['arab','السعودية','مصر','رعب','حارة','مدرسة','سيارات','ksa','saudi','egypt'],
 'Índia': ['india','indian','desi','hindi','village india','cricket','auto rickshaw','bharat','kite','patang'],
 'Rússia': ['россия','russia','деревня','школа','район','гопник','дача'],
}
jogos = {}
for pais, termos in SEM.items():
    for t in termos:
        d = radar.http('https://apis.roblox.com/search-api/omni-search?searchQuery=' + urllib.parse.quote(t) + f'&pageToken=&sessionId={radar.SESS}&pageType=all')
        for grp in (d or {}).get('searchResults', []):
            for g in grp.get('contents', []):
                j = jogos.setdefault(g['universeId'], dict(id=g['universeId'], nome=g['name'], slug=(g.get('canonicalUrlPath') or '').split('/')[-1], online=g.get('playerCount') or 0, up=g.get('totalUpVotes') or 0, paises=set()))
                j['paises'].add(pais)
        time.sleep(0.25)
ids = list(jogos)
for i in range(0, len(ids), 50):
    d = radar.http('https://games.roblox.com/v1/games?universeIds=' + ','.join(map(str, ids[i:i+50])))
    for g in (d or {}).get('data', []):
        jogos[g['id']].update(criado=(g.get('created') or '')[:10], visitas=g.get('visits') or 0, g2=g.get('genre_l2') or '', online=g.get('playing') or 0)
    time.sleep(0.25)
for j in jogos.values():
    j['paises'] = sorted(j['paises'])
json.dump(list(jogos.values()), open(os.path.join(radar.DADOS, 'benchmark_local.json'), 'w'), ensure_ascii=False)
print('jogos', len(jogos))
