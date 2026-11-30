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
            if code=='TS EN 15259 / EPA Method 1':
                notes[code]=[
                    'Kaynak ayrımı: EN15259 tam metni eksik; bu başlık iki yöntemin bütün koşullarının nihai onayı değildir. EPA1 girdap kontrolü ve EN ISO16911 noktasal yön şartları ayrı değerlendirilir.',
                    'EPA Method1 §11.4: bütün travers noktalarının null açılarını işaretleri birbirini götürmeden mutlak değerle ortala; sıfır açılı noktalar da paydadadır. Ortalama |α| >20° ise bu prosedüre göre akış uygun değildir; gerekli yetkili onaylı alternatif yöntem gerekir. Bu, her nokta için 20° sınırı değildir.',
                    'EN ISO16911-1 §9.3.5: herhangi bir noktada teğetsel açı >15° ise yön/hız ölçebilen yöntem ve uygun noktasal düzeltme gerekir. EPA ortalamasının 20° altında olması EN ölçüm yerini otomatik uygun yapmaz. Kaynak L04 PDF26–27.',
                    'Nokta artırmak veya rapora sapma notu yazmak uygunsuz girdabı kendiliğinden uygun hale getirmez. Uygulanabilir alternatif prosedürün tüm koşulları ve gereken onay ayrıca sağlanır.',
                    'Platform, gerçek kesit, port erişimi, bozucu etki mesafeleri, ters akış ve temsil edicilik seçili metoda göre değerlendirilir. Dairesel/dikdörtgen grid ile EPA grafikleri birbirinin yerine kullanılmaz.',
                    'EPA1 kaynak nüshası: 30.05.2023, §11.4; https://www.epa.gov/system/files/documents/2023-09/2023%20Final%20MS%20%20Method%201_0.pdf . Ayrıntılı adımlar uygulamadaki uygunsuz ölçüm yeri/girdap bölümündedir.']
                continue
            if code=='ISO 12141':
                notes[code]=[
                    'Kaynak baskısı: eldeki D31, TS ISO12141:2004 / ISO12141:2002 esaslıdır. ISO12141:2024 tam metni bulunmadığı için bu başlık yeni baskının saha talimatı olarak sunulmaz.',
                    'Düşük tozda blank, filtre hazırlığı/tartımı, kaçak, temsil edici grid, hedef kütle ve gaz referansı birlikte değerlendirilir. Nokta sayısı veya baca ağzı mesafesi eski nottaki tek sayıdan güncel baskıya genellenmez.',
                    'EN13284-1 veya ISO9096 seçilecekse kendi kartı ve kendi kaynak baskısı kullanılır; eksik ISO12141:2024 bu yöntemlerin sayılarıyla tamamlanmış sayılmaz.']
                continue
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
