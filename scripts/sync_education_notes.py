"""Katalog eğitim notlarında düzeltilmiş saha kartlarıyla çelişen eski reçete kalmasın."""
import json
from pathlib import Path

ROOT=Path(__file__).resolve().parents[1]
guide=json.loads((ROOT/'assets/field_guide.json').read_text(encoding='utf-8'))
profiles={p['id']:p for p in guide['profiles']}
index=json.loads((ROOT/'assets/source_index.json').read_text(encoding='utf-8'))
rows={r['code']:r for r in index['auditMatrix']['rows']}
aliases={'PAH / ISO 11338-1':'TS ISO 11338 / ilgili PAH saha uygulamaları'}
for filename in ('education_notes.json','education_notes_extra.json'):
    path=ROOT/'assets'/filename
    notes=json.loads(path.read_text(encoding='utf-8'))
    for code,old in notes.items():
        row=rows.get(aliases.get(code,code))
        selected=[profiles[pid] for pid in row['profileIds']] if row else []
        if code=='TS ISO 12039':selected=[profiles['gases_iso12039']]
        if not selected:
            prefix='Kaynak türü: arşiv eğitim/talimat aktarımı; tam birincil standartla nihai karşılaştırması tamamlanmadı. Sayısal hükümleri güncel metot diye kullanmadan kaynak baskısını ve kurum uygulamasını doğrula.'
            if old and old[0].startswith('Kaynak türü:'):old=old[1:]
            notes[code]=[prefix]+old
            continue
        revised=['Kaynak eşleştirmesi: bu eğitim özeti, parametre rehberindeki ayrı metot/varyant kartlarından üretilir. Eski eğitim/talimat reçetesi güncel standart şartı olarak birleştirilmez; ayrıntılı aşamalar ve açık koşullar ilgili karttadır.']
        if row and row['state']!='field_sections_checked':revised+=row['remaining']
        for p in selected:
            revised.append(f"{p['method']} — {p['variant']}. Kaynak: {', '.join(p['sources'])}.")
            revised.append(' | '.join(f"{x['label']}: {x['value']}" for x in p['limits']))
        # Genel aşamalar varyanta göre değişebilir; kimliği her cümlede koru.
        for p in selected:
            for title in ('Kaçak kontrolü','Geri kazanım','Saklama ve taşıma'):
                items=next(s['items'] for s in p['phases'] if s['title']==title)
                revised.append(f"{p['variant']} · {title}: "+' '.join(items))
        notes[code]=revised
    path.write_text(json.dumps(notes,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
    print(f'{filename}: {len(notes)} başlık; kaynak eşleştirmesi güncellendi.')
