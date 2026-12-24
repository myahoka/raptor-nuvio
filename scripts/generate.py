#!/usr/bin/env python3
"""Raptor katalog üretici: TMDB'den Türkçe katalog JSON'ları üretir.
Sadece katalog verisi (afiş, açıklama, puan). İzleme kaynağı üretmez.
TMDB_API_KEY ortam değişkeni gerekir (GitHub Actions secret)."""
import json, os, pathlib, urllib.parse, urllib.request, time
KEY=os.environ.get('TMDB_API_KEY','').strip()
ROOT=pathlib.Path(__file__).resolve().parent.parent
IMG='https://image.tmdb.org/t/p/w500'; BG='https://image.tmdb.org/t/p/w780'
PLATFORMS={'Netflix':'8','Disney+':'337','Prime':'9|119','Max':'384','Apple TV+':'350','MUBI':'11'}
GENRES_MOVIE={'Aksiyon':28,'Komedi':35,'Dram':18,'Gerilim':53,'Korku':27,'Bilim Kurgu':878,'Macera':12,'Suç':80,'Gizem':9648,'Fantastik':14,'Animasyon':16,'Aile':10751,'Romantik':10749,'Tarih':36,'Savaş':10752,'Belgesel':99,'Müzik':10402,'Western':37}
GENRES_TV={'Aksiyon':10759,'Komedi':35,'Dram':18,'Gerilim':9648,'Korku':9648,'Bilim Kurgu':10765,'Macera':10759,'Suç':80,'Gizem':9648,'Fantastik':10765,'Animasyon':16,'Aile':10751,'Romantik':10749,'Tarih':36,'Savaş':10768,'Belgesel':99,'Müzik':10402,'Western':37}
cache={}
def get(path,params):
    if not KEY: raise SystemExit('TMDB_API_KEY yok')
    q=urllib.parse.urlencode({**params,'api_key':KEY,'language':'tr-TR'})
    url=f'https://api.themoviedb.org/3/{path}?{q}'
    if url in cache: return cache[url]
    with urllib.request.urlopen(url,timeout=30) as r: data=json.load(r)
    cache[url]=data; time.sleep(0.05); return data
def imdb_id(kind,tmdb_id):
    try:
        d=get(f'{kind}/{tmdb_id}/external_ids',{})
        return d.get('imdb_id')
    except Exception: return None
def metas(kind,params,pages=3):
    out=[]; seen=set()
    for page in range(1,pages+1):
        d=get(f'discover/{kind}',{**params,'page':page,'include_adult':'false'})
        for it in d.get('results',[]):
            if it['id'] in seen: continue
            seen.add(it['id'])
            iid=imdb_id(kind,it['id'])
            date=it.get('release_date') or it.get('first_air_date') or ''
            out.append({'id':iid or f"tmdb:{it['id']}",'type':'movie' if kind=='movie' else 'series',
              'name':it.get('title') or it.get('name') or '',
              'poster':IMG+it['poster_path'] if it.get('poster_path') else None,
              'background':BG+it['backdrop_path'] if it.get('backdrop_path') else None,
              'description':it.get('overview') or '',
              'releaseInfo':date[:4],
              'imdbRating':str(round(it.get('vote_average',0),1)) if it.get('vote_average') else None})
    return [m for m in out if m['name']]
def write(rel,data):
    p=ROOT/rel; p.parent.mkdir(parents=True,exist_ok=True)
    p.write_text(json.dumps({'metas':data},ensure_ascii=False,separators=(',',':')))
    print(rel,len(data))
def main():
    for kind,typ,genres in [('movie','movie',GENRES_MOVIE),('tv','series',GENRES_TV)]:
        date_field='primary_release_date' if kind=='movie' else 'first_air_date'
        write(f'catalog/{typ}/populer.json',metas(kind,{'sort_by':'popularity.desc','vote_count.gte':50}))
        write(f'catalog/{typ}/son-eklenen.json',metas(kind,{'sort_by':f'{date_field}.desc','vote_count.gte':20,f'{date_field}.lte':'2027-12-31'}))
        write(f'catalog/{typ}/imdb.json',metas(kind,{'sort_by':'vote_average.desc','vote_count.gte':5000 if kind=='movie' else 1000}))
        write(f'catalog/{typ}/yerli.json',metas(kind,{'sort_by':'popularity.desc','with_origin_country':'TR','vote_count.gte':10}))
        for name,pid in PLATFORMS.items():
            write(f'catalog/{typ}/platformlar/genre={name}.json',metas(kind,{'sort_by':'popularity.desc','with_watch_providers':pid,'watch_region':'US','vote_count.gte':20},pages=2))
        write(f'catalog/{typ}/platformlar.json',metas(kind,{'sort_by':'popularity.desc','with_watch_providers':'8','watch_region':'US'},pages=2))
        for name,gid in genres.items():
            write(f'catalog/{typ}/turler/genre={name}.json',metas(kind,{'sort_by':'popularity.desc','with_genres':gid,'vote_count.gte':50},pages=2))
        write(f'catalog/{typ}/turler.json',metas(kind,{'sort_by':'popularity.desc','with_genres':genres['Aksiyon']},pages=2))
if __name__=='__main__': main()
