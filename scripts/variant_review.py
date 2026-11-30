"""30 Kasım 2026: farklı toplama ilkelerinin kaynak izli saha karşılaştırması."""
from copy import deepcopy


def extend(data, profile, node, imp, meter, delivery):
    byid = {p['id']: p for p in data}

    def phase(p, title):
        return next(s['items'] for s in p['phases'] if s['title'] == title)

    def add(pid, parameter, method, version, variant, refs, train, limits, notes, gaps, evidence):
        p = profile(pid, parameter, method, version, variant, refs, train, limits, notes,
                    state='sections_checked', gaps=gaps)
        p['evidence'] = [dict(field=k, references=r, clause=c) for k, r, c in evidence]
        data.append(p)
        return p

    # Siklon, isteğe bağlı ilk absorpsiyon şişesiyle aynı bileşen değildir.
    base = byid['halogen_epa26a']
    base['variant'] = 'Siklonsuz — doymamış gaz; ilk kondensat impingeri isteğe bağlı'
    base['gaps'] = ['Doymuş gazda ayrı siklonlu kartı seç. Hedef halojenler, HBr/Cl₂ girişimi ve laboratuvarın sıcaklık/analit kararlılık planı tamamlanmalıdır.']
    for n in base['train']:
        if n['kind'] == 'probe':
            n['content'] = 'Cam/kuvars nozül, metal olmayan iç prob; 120–134 °C'
        if n['kind'] == 'filter':
            n['content'] = 'PTFE mat; PTFE destek ve uygun sızdırmaz conta; 120–134 °C'
    phase(base, 'Hazırlık')[:] = [
        s.replace('Bu kartın düz çizimi siklonsuz seçenektir, doymuş kaynağa aynen atanmaz.',
                  'Bu kart siklonsuzdur; doymuş kaynakta ayrı siklonlu varyant seçilir.')
        for s in phase(base, 'Hazırlık')]
    phase(base, 'Geri kazanım')[:] += [
        '§8.1.6 başlığı “Optional” olsa da işlem koşulu açıktır: siklon kullanılmışsa veya filtreden görünür sıvı kalmışsa şartlandırılmış ortam havasıyla kurutma uygulanır. 120–134 °C’de düşük debi; ilk 30 dk sonunda kontrol, sıvı varsa 15’er dk tekrar. Siklon tamamen kuruyana kadar sürdür. Bu süre baca örnekleme süresine/hacmine eklenmez.',
        'Kurutma örneğindeki ΔH=1 inH₂O ≈249 Pa bir orifis basınç farkıdır; 1 L/dk debi değildir. Şartlandırma tüpünde yaklaşık 150 g taze 8–20 mesh NaOH kaplı silika veya eşdeğeri; iki uçta ≥1 cm uygun elyaf tutulur (§6.1.8).',
        'İsteğe bağlı kondensat impingeri ölçüm sırasında dolarsa çıkarılan sıvıyı sakla; yeniden eklenen 50 mL 0,1 N H₂SO₄’ü nem bilançosunda ayrıca kaydet. Sökmeden önce kaçak kontrolü yap (§8.1.5).']
    base['evidence'].append(dict(field='Koşullu kurutma / nem bilançosu', references=['W11:4,6-8'], clause='§6.1.8, §8.1.3–6'))
    wet = deepcopy(base)
    wet.update(id='halogen_epa26a_cyclone', variant='Siklonlu — doymuş gaz / damlacık tutma; ilk impinger isteğe bağlı')
    wet['train'].insert(1, node('cyclone', 'cyclone', 'Isıtılmış siklon',
        'Cam veya PTFE; prob ile filtre arasında, ısıtmalı kutuda 120–134 °C; filtre doğrudan çıkışında'))
    phase(wet, 'Hazırlık')[:] = [s for s in phase(wet, 'Hazırlık') if 'Bu kart siklonsuzdur' not in s]
    phase(wet, 'Hazırlık').insert(0,
        'Doymuş gazda §6.1.4 siklon gerektirir; doymamış ama damlacıklı gazda da filtreyi korumak için önerilir. Siklon zorunluluğu, filtre sonrasındaki isteğe bağlı 50 mL asitli kondensat impingerini zorunlu yapmaz.')
    phase(wet, 'Hazırlık').append(
        'Eşzamanlı partikül tayininde alternatif PTFE iç prob/siklon/filtre tutucusu kullanılmaz; PTFE filtre desteği korunur ve iki metodun ısıtma koşulları birlikte karşılanır (§2.1 notu).')
    wet['gaps'] = ['Hedef analitler ve olası HBr/Cl₂ girişimi laboratuvarla eşleştirilir. HF/HBr/Br₂ için klorürün dört haftası otomatik atanmaz. Özel kaynak hükmü/onay ve eşzamanlı PM koşulları ayrıca doğrulanır.']
    wet['evidence'].append(dict(field='Siklonun yeri / zorunluluğu / PM', references=['W11:1-4,6-7'], clause='§2.1 notu, §6.1.4–8, §8.1.3–6'))
    data.append(wet)

    # EN 1948 ana metni, Ek B örneğinden bağımsız <%5 şartını zaten veriyor.
    dioxin_leak = [
        '§7.2(c): her örnekleme öncesi ve sonrası nozül kapalıyken, örnekleme sırasında kullanılan en düşük basınca boşalt; kaçak debisi normal örnekleme debisinin <%5’i olmalıdır. §9.3.4.2 örnekleme hattı/ekseni değişiminde de kaçak testi ister. Vakum, kaçak debisi ve kabulü kaydet.',
        'Ek B işletim örneklerinin ek test ayrıntıları ana metindeki <%5 koşulunun yerine geçirilmez. Kaçak testi basıncı/debisi ile izokinetik ayar ayrı kontrol edilir.']
    dioxin_prep = [
        'Numuneye temas eden yüzeyler son adsorpsiyon kademesine kadar cam/kuvars/titanyum; sızdırmazlık elemanları PTFE, bağlantıda gres yok (§6.2, §9.3.3).',
        'Filtre verimi: en büyük planlı debide >%99,5 @0,3 µm veya %99,9 @0,6 µm. Her tasarım için son tutma kademesini çiftleyerek ayrı validasyon: orijinal trende toplam I-TEQ’nun >%90’ı bulunmalı; kampanyada adsorber sıcaklığı validasyondaki ortalamayı aşmamalı (§7.1).',
        '§7.2 Tablo 1: 10 m³ kuru baca gazı ve 0,1 ng I-TEQ/m³ hedefi için ¹³C₁₂-PeCDF 400 pg, HxCDF 400 pg, HpCDF 800 pg; örnekleme standart çözeltisi ≥100 µL ve %4 tetradekan keeper. Beklenen kütle çok farklıysa miktar uyarlanır; değiştirilen işaretli parça yeniden işaretlenip toplam ekleme kaydedilir.',
        'Her örnekleme standardının geri kazanımı ilgili ekstraksiyon standardına göre >%50 olmalı (§7.2(k)). Bu örnekleme standardı şartı, EN 1948-2/3’teki tüm analitik kabul koşullarının yerine geçmez.']
    dioxin_blank = [
        'Seri öncesi saha blankı aynı yerde kurulur; prob bacaya sokulmaz, gaz çekilmez, kaçak testi ve söküm yapılır. Blank aynı numune gaz hacmine göre ≤%10 ELV; sonuçtan çıkarılmaz, ölçülen sonuç blanktan küçükse ≤blank raporlanır (§7.3).',
        'Sahada tekrar kullanılan numuneye temas eden yüzeylerin temizlik sonrası son yıkaması saklanır; takip eden numune ELV’yi aşarsa analiz edilir. Aynı proses/aynı prosedürün kampanya koşulları sağlanmadan tek blank bütün farklı işlere genellenmez.']
    dioxin_store = [
        '§9.3.5.2: karanlıkta, yaklaşık 25 °C oda sıcaklığını aşmadan; bütün numune kapları için teslim zinciri. Bulaşmayı önleyen, alüminyum astarlı vidalı kapak önerilir; cam/folyo ve temiz kutu seçili fraksiyona göre kullanılır.',
        'İncelenen Part 1 numune saklama maddesi sayısal genel azami analiz/ekstraksiyon süresi vermez. EN 1948-2/3 ve laboratuvarın onaylı kabul planıyla süreyi eşleştir; PAH’ın −7 °C veya 1 haftası dioksine aktarılmaz.']
    dioxin_volume = '§7.2 notunda tayin sınırı için en az 4 m³ baca gazı numunesi önerilir; koşulsuz minimum değildir. LOQᵢ≤0,5 pg/m³ / I-TEFᵢ hedefi, gerçek laboratuvar kapasitesi ve gaz referansı ile planla.'
    dioxin_time = 'Mevzuat/ölçüm planı belirler. §7.2 notunda tarihli 2000/76/EC atfı 6–8 saat, standart validasyonu 6 saattir; bu atıf güncel Türkiye mevzuatı yerine geçirilmez.'
    for p in [p for p in data if p['method'] == 'EN 1948-1']:
        p['sourceVersion'] = 'EN 1948-1:2006 — eldeki nüsha DS/EN, TS kabulü ayrı eşleştirilir'
        p['reviewState'] = 'sections_checked'
        phase(p, 'Hazırlık')[:] += deepcopy(dioxin_prep)
        phase(p, 'Kaçak kontrolü')[:] = deepcopy(dioxin_leak)
        phase(p, 'Geri kazanım')[:] += deepcopy(dioxin_blank)
        phase(p, 'Saklama ve taşıma')[:] = deepcopy(dioxin_store)
        p['limits'][1]['value'] = dioxin_volume
        p['limits'][3]['value'] = dioxin_time
        if p['id'] == 'dioxin_en1948_filter':
            phase(p, 'Kaçak kontrolü').append('Ek B.4 ayrıca atmosferin 50 kPa altında <0,03 m³/saat =0,5 L/dk örneğini verir; genel <%5 koşulu da sağlanır.')
            phase(p, 'Örnekleme').append('Ek B.4 manuel örnekte okumalar her 10 dk alınır; ana metnin ≥15 dk kaydı bu varyantın daha sık kaydını kaldırmaz. B.4.1 çiy–120 °C, B.4.8 çiy+10 ve <125 °C yazar; bu farklı ifadeler planla birlikte değerlendirilir.')
        p.setdefault('evidence', []).append(dict(field='Genel minimumlar / blank / işaretli standart / saklama',
            references=['D25:18-26'], clause='§6.2, §7.1–7.6, Tablo 1, §9.3.3–5'))

    common_dioxin = {
        'Hazırlık': dioxin_prep,
        'Kaçak kontrolü': dioxin_leak,
        'Örnekleme': ['İzokinetik ve temsil edici noktalar EN 13284-1 bağlantılıdır. Genel en az 15 dk aralıkla baca hızı/T, çekiş, filtre ve adsorber T; örnekleme boyunca O₂ kaydı. Varyantın daha sık aralığı varsa onu uygula.'],
        'Geri kazanım': dioxin_blank,
        'Saklama ve taşıma': dioxin_store,
        'Laboratuvara teslim': delivery + ['İşaretli standart kimliği/miktarı/ekleme yeri, değiştirilen parçalar, tüm fraksiyonlar, blanklar, gaz hacmi bazı ve sıcaklık geçmişini teslim et.']}
    gaps_dioxin = ['EN 13284-1 tarihli atfı, EN 1948-2/3 tam analitik hükümleri ve Türkiye ulusal baskı/mevzuat eşleşmesi henüz kapanmadı. Ek B bir işletim örneğidir; seçili cihazın validasyonu ayrıca gösterilir.']

    notes = deepcopy(common_dioxin)
    notes['Hazırlık'].insert(0, 'Ek B.7: 2 L kondensat kabına 200 mL saf su; ayrı bubbler içine 200 mL etilen glikol. Adsorber modülü PU köpük → düz cam elyaf filtre → PU köpüktür. Dietilen glikol/su 1:2 reçetesi bu varyanta ait değildir.')
    notes['Hazırlık'].append('B.7.4 ilk bubbler içeriğine, B.7.5(e) kondensat kabına örnekleme standardı eklenmesini yazar; §7.2(f) kondensat/filtre/adsorban seçeneklerini içerir. Gerçek ekleme yeri ve toplam miktar laboratuvar planında açık olmalı; eklemeler hesapta çift sayılmaz.')
    notes['Kaçak kontrolü'].append('B.7.6 nozül kapalıyken saptanabilen akış varsa kaçağın giderilmesini ister; genel <%5 şartı ayrıca korunur.')
    notes['Örnekleme'] += ['Önce soğutma suyu; nozül akışa tersken yerleştir, doğru noktada akışa çevir ve çekişi izokinetik ayarla. Soğutulmuş prob sonrası gaz <20 °C; donma yok; kondensat ve bubbler buzda. Hız değişimine göre her 5 veya 10 dk baca şartları/debi ayarı (B.7.7–8).',
        'Kondensat kabı dolarsa yeni kap işaretli standartlı hazırlanır ve eklenen miktar geri kazanım hesabına dahil edilir.']
    notes['Geri kazanım'] += ['B.7.9: valfi kapat, pompayı durdur, probu çıkar; prob soğuyana kadar soğutmayı sürdür. Son hacmi ve kaçağı kaydet.',
        'Prob içinden yaklaşık 400 mL aseton ve ardından yaklaşık 400 mL tolueni kondensat kabına al. İç probu ayırıp uçlarını folyoyla kapat; adsorber modülünü temiz alanda ayırıp folyoyla sar. Kondensat/bubbler cam bağlantılarını aseton sonra toluenle durula; şişeleri tıpala. Bu hacimler diğer dioksin varyantına evrensel atanmaz.']
    p = add('dioxin_en1948_cooled1', 'Dioksin / furan', 'EN 1948-1',
        '2006 — DS/EN nüshası', 'Ek B.7 — soğutulmuş prob, etilen glikol ve PU–filtre–PU',
        ['D25:16,18-26,50-53'], [
            node('probe','probe','Su soğutmalı nozül / iç prob','Titanyum/kuvars/borosilikat; çıkış gazı <20 °C'),
            node('condensate','trap','Kondensat kabı','2 L kapasite; buz banyosu','Başlangıçta 200 mL saf su'),
            imp(1,'Etilen glikol — buz banyosunda','200 mL'),
            node('pu1','adsorber','PU köpük 1','Doğrulanmış temiz adsorber'),
            node('filter','filter','Düz cam elyaf filtre','İki PU köpük arasında; son adsorpsiyondan önce'),
            node('pu2','adsorber','PU köpük 2','Son tutma kademesi'),
            node('dryer','trap','Kurutma kulesi','Yenilenmiş silika jel; bu örnekte evrensel gram verilmez'), meter],
        ['Ek B.7 doğrulanmış baca gazı aralığı 0,5–2,5 m³/saat =8,33–41,67 L/dk; nozül başında izokinetik.', dioxin_volume,
         'Prob sonrası <20 °C, donma yok; kap ve bubbler buzda. Isıtılmış ön filtrenin <125 °C kuralı bu soğutulmuş prob düzeni değildir.', dioxin_time],
        notes, gaps_dioxin + ['B.7.4 / B.7.5 işaretli standart ekleme yerleri birlikte yazılı planlanmalıdır.'],
        [('Tren / başlangıç dolumu / kontrol / geri kazanım',['D25:50-53'],'Ek B.7.1–9; Şekil B.9'),
         ('Minimum kalite / koruma',['D25:18-26'],'§6–9')])

    def mixing_diagram(pid, sample_filter, sample_adsorber, air_label, air_content):
        return dict(type='mixing', asset=f'assets/diagrams/{pid}.png',
            shared=[node('probe','probe','Baca nozülü / ısıtılmış prob','İzokinetik baca gazı; prob baca sıcaklığında'),
                    node('mixer','splitter','Karıştırma kanalı','İki giriş birleşir; karışım <40 °C, yoğuşma yok')],
            dilution=dict(label=air_label, content=air_content, nodes=[
                node('air_dryer','trap','Temiz hava hazırlığı','Kurutma; gerekiyorsa soğutma'),
                node('air_meter','meter','Seyreltme havası debisi','Ayrı kalibre ölçüm; T/P bazını kaydet'),
                node('air_filter','filter','Seyreltme havası filtresi','Karıştırıcı girişinden önce'),
                node('air_adsorber','adsorber','Hava adsorbanı / kontrol kademesi',air_content)]),
            branches=[dict(id='sample', label='Toplam karışım — tek örnek çıkışı', nodes=[
                node('filter','filter','Numune filtresi',sample_filter),
                node('adsorber','adsorber','Numune katı adsorbanı',sample_adsorber),
                node('total_meter','meter','Toplam gaz debisi / çekiş','Baca + seyreltme havası; T/P bazını kaydet')])])

    for manual in (False, True):
        notes = deepcopy(common_dioxin)
        annex = 'B.6' if manual else 'B.5'
        notes['Hazırlık'].insert(0, f'Ek {annex} bilgi amaçlı seyreltme örneği: kuru/filtreli hava ile karışım; numune filtresi → PU köpük. İmpinger dolumu yoktur. Hava girişindeki filtre/PU ve doğrulama PU’su ayrı tutulur; bir VOC tüpü şeması değildir.')
        notes['Hazırlık'].append('Ek B.5.4: filtreye standart çözeltisi 20–30 µL’lik bölümlerle dağıtılır, kullanmadan önce ≥2 saat beklenir. Genel ≥100 µL toplam çözelti şartı bu küçük dağıtım porsiyonlarıyla karıştırılmaz.')
        notes['Kaçak kontrolü'].append('Ek B.6.3: hem prob hem kurutma kulesi girişi kapalı, 75 kPa’ya boşaltılıp pompa valfi kapanır; basınç artışı <0,2 kPa/dk. Bu değer <%5 debi testini kendiliğinden ikame etmez; basınç bazı cihaz/uygulama planında açıklanır.' if manual else 'Ek B.5.6: nozül kapalı, örnekleme minimum basıncında kaçak <%5 toplam karışım debisi; iki girişin sızdırmazlığını ekipman prosedürüne göre doğrula.')
        notes['Örnekleme'] += ['§7.5: numune filtresinde yoğuşma önlenir; katı adsorber filtre arkasında. Seyreltme havası doğrulama adsorpsiyon kademesi her ölçümden sonra değiştirilip saklanır; sonuç ELV’yi aşarsa analiz edilir, aksi halde elden çıkarılabilir. Saha blankına bu kademe dahildir.',
            'Baca gazı debisi ile toplam karışım ve seyreltme havası debileri ayrı büyüklüklerdir. Baca payı, aynı T/P ve nem bazına düzeltilmiş toplamdan hava payı çıkarılarak belirlenir; sayaçların ham sıcaklıkları farklıyken doğrudan çıkarma yapılmaz. Bu düzende tek karışım çıkışı vardır; fazla çıkışlı VOC düzeninin Vout kuralı aktarılmaz.',
            'Filtre sıcaklığı <40 °C hedeflenir; ek örnekte “40 °C’yi aşmama” yazımı vardır. Ana ilke §5.1.3 <40 °C’dir; daha yüksek T için eşdeğer sonuç gösterilmeden sınır gevşetilmez.']
        notes['Geri kazanım'] += ['B.5.9: nozül/prob ve filtre kutularını dikkatle ayır. Numune filtre/PU’su ile seyreltme havası filtre/PU/doğrulama kademesini ayrı temiz kutularda taşı.',
            'Nozül/prob/filtre kutularını aseton sonra toluenle yıka. Gerekirse asetona batırılmış cam yünü swabı filtreyle birlikte ekstraksiyona ver. Yıkamaları karanlıkta ortam sıcaklığının altında koru. Bu varyantta evrensel 400+400 mL dolum/yıkama atanmaz.']
        pid = 'dioxin_en1948_dilution_' + ('manual' if manual else 'auto')
        p = add(pid,'Dioksin / furan','EN 1948-1','2006 — DS/EN nüshası',
            f'Ek {annex} — '+('manuel' if manual else 'otomatik')+' seyreltme; iki giriş, tek karışım çıkışı',
            ['D25:16,18-26,44-49'], [],
            ['Ek B.5/B.6 doğrulanmış BACA GAZI 1,5–4 m³/saat =25–66,67 L/dk. Toplam seyreltilmiş akış bu değer değildir; izokinetik baca payı kontrol edilir.',dioxin_volume,
             'Karışım/numune filtresi <40 °C, yoğuşma yok; adsorber sıcaklığı validasyon ortalamasını aşmaz.',dioxin_time],
            notes,gaps_dioxin,
            [('Seyreltme / kontrol kademesi',['D25:16,20-22'],'§5.1.3, §7.1–7.5'),
             ('Varyant / debi / geri kazanım',['D25:44-49'],'Bilgi amaçlı Ek B.5/B.6; Şekil B.6/B.8')])
        p['diagram'] = mixing_diagram(pid,'Düz cam elyaf (B.5)' if not manual else 'Katlanmış cam elyaf (B.6)',
            'PU köpük; doğrulanmış yakalama, ışık koruması','Seyreltme havası',
            'PU ve doğrulama PU’su; hava filtre/adsorban ünitesini her ölçümde değiştir/sakla; §7.5 koşullu analiz')

    # Part 1'in genel ekstraksiyon süresi bütün PAH varyantlarına aittir.
    pah_deadline = 'ISO 11338-1 §4.2(j): numune karanlıkta −7 °C; ekstraksiyon 1 hafta içinde, tercihen 24 saat içinde. Part 2’nin 0–4 °C / 1 hafta ve ≤−15 °C / 1 ay seçenekleri farklı metinlerdir; uzun seçeneği otomatik süre uzatma sayma, iki bölümün birlikte karşılandığı yazılı planı kullan.'
    for p in [p for p in data if 'ISO 11338' in p['method']]:
        phase(p,'Saklama ve taşıma').insert(0,pah_deadline)
        p['evidence'].append(dict(field='Genel ekstraksiyon süresi',references=['D27:9'],clause='§4.2(j): 1 hafta, tercihen 24 saat'))

    pah_base = byid['pah_iso11338_b']
    pah_store = deepcopy(phase(pah_base,'Saklama ve taşıma'))
    pah_common = {
        'Hazırlık':['Hedef PAH bileşikleri, gaz/partikül fazı, adsorban verimi, tayin sınırı ve ISO 11338-2 laboratuvar yöntemi planlanır. Farklı A/B/C düzenleri için kaynak eşdeğerliği kanıtlanmış genel sonuç iddiasında bulunma.',
                    'Ön etüt: gerçek kesit, hız/T profili, gaz bileşimi/nem, basınç, izokinetik nozül ve kalibrasyon. Her filtre/çözücü/reaktif partisinin PAH arka planını denetle; temas eden camlar ışık korumalı, temiz, mühürlü taşınır.'],
        'Kaçak kontrolü': ['ISO 11338-1 §4.2(c) her örnekleme öncesi kaçak testi ister; bağlantıda gres yok. Son/ara kontroller seçili düzen ve onaylı planla kaydedilir.'],
        'Örnekleme':['Temsil edici kesit noktalarında ISO 9096 bağlantılı izokinetik çekiş. Filtre/adsorban temas hızı ve kapasitesi hedef bileşikler için doğrulanır; tek sabit debi bütün cihazlara atanmaz. Gaz hacmi, T/P, nem, O₂, süre ve süreç değişimlerini kaydet.'],
        'Geri kazanım':['Probun her örnek sonrası nicel geri kazanımı gerekir; kalıcı partikülde asetona batırılmış kuvars yünü swabı filtreyle ekstrakte et. Sahada yeniden kullanılan parçaların temizlik sonrası son yıkamasını sakla; bulaşma şüphesinde analiz et. Blank sonucu numuneden otomatik çıkarılmaz (§4.2–4.3).'],
        'Saklama ve taşıma':pah_store,
        'Laboratuvara teslim':delivery+['Filtre, adsorban, kondensat/yıkama ve varsa iç prob/backup fraksiyonları; işaretli standart, gaz payı ve referans koşulları, ham ve düzeltilmiş hacimler ve süre geçmişi ayrı teslim edilir.']}
    pah_gaps=['Part 1 ve Part 2 koruma/ekstraksiyon hükümleri birlikte yazılı planlanmalıdır. ISO 9096 tarihli atfı ve tüm analitik yeterlilik değerlendirmesi tamamlanmadı; kaynak aralıkları cihaz bağımsız sabit ayar değildir.']
    notes=deepcopy(pah_common)
    notes['Hazırlık'].append('Yöntem A: parafin yağı emdirilmiş cam elyaf filtre esasen 4–7 halkalı PAH’ı toplar. 2–3 halkalı daha uçucu PAH raporlanacaksa filtre sonrası katı adsorban ve seyreltme havası kontrolü gerekir. Bu çizim adsorbanlı seçenektir.')
    notes['Hazırlık'].append('İç standart uygulanmış filtre için ≥2 saat bekle. Saflaştırılmış seyreltme havasının filtre/adsorban ünitesini üzerinden 100 m³ hava geçince değiştir; bu, EN 1948’in her ölçümde değişen doğrulama kademesiyle aynı sıklık değildir.')
    notes['Kaçak kontrolü'].append('§5.3.2: hem prob nozülü hem hava kurutma kulesi girişi kapalı; kullanılan en düşük mutlak basınca boşaltıp kesme valfini kapat. Kaçak hacim/debisi örnekleme akışının <%5’i; büyükse bulup gider.')
    notes['Örnekleme'] += ['§5.3.1 manuel ayar en az her 10 dk; otomatik değerlendirme 1 s aralıklarla akış/şart kontrolü. Filtre <40 °C, yoğuşma yok. Gövdedeki 40 °C ayar örneği, minimum şarttaki <40 °C sınırını ortadan kaldırmaz.',
        'Seyreltme havası ve toplam karışım ayrı ölçülür; aynı T/P/nem bazında fark baca gazı payını verir. Toplam seyreltilmiş karışımı doğrudan baca örnek hacmi diye kullanma.']
    notes['Geri kazanım'].append('§5.3.3: filtre UV’den korunmuş, hava sızdırmaz muhafazada; adsorban kartuşta cam tıkaçlı ve karanlıkta. Filtre, adsorban ve numuneye ait yıkamalar analize dahildir; hava girişindeki filtre/adsorban bulaşma blankı için ayrıca incelenebilir.')
    pid='pah_iso11338_a'
    p=add(pid,'PAH','ISO 11338-1','2003','Yöntem A — seyreltme; uçucu PAH için katı adsorbanlı',
        ['D27:8-13,20-22','D28:10,16-17'],[],
        ['Prob içindeki BACA GAZI önerisi 2–8 m³/saat =33,33–133,33 L/dk; toplam karışım/temiz hava akışı değildir. İzokinetik ve cihaz doğrulaması gerekir.',
         '§5.1 tipik yeterli toplama 8–10 m³; her hedef için zorunlu evrensel hacim değildir. Tayin sınırına göre baca payı/standart hacim planlanır.',
         'Prob baca sıcaklığında; seyreltilmiş gaz/filtre <40 °C, yoğuşma yok. Koruma/ekstraksiyon sıcaklığı ayrı izlenir.',
         '§5.1 tipik yaklaşık 1,5 saat yeterli toplama örneğidir; zorunlu sabit süre değildir. Hedef hacim ve analitik yeterlilikle planla.'],
        notes,pah_gaps,[('Yöntem A / debiler / kaçak / örnekleme',['D27:10-13,20-22'],'§5.1–5.3; Ek B.1.2'),
        ('Koruma ve genel ekstraksiyon',['D27:9,12','D28:10,16-17'],'§4.2(j), §5.3.3; Part 2 HPLC/GC-MS')])
    p['diagram']=mixing_diagram(pid,'Parafin yağı emdirilmiş cam elyaf; <40 °C, yoğuşma yok',
        '2–3 halkalı hedef PAH için gerekli; doğrulanmış sorbent','Seyreltme havası',
        'Hava temizleme filtresi/adsorbanı: 100 m³ hava geçişinden sonra değişim; hedefe göre blank')

    notes=deepcopy(pah_common)
    notes['Hazırlık'].append('Yöntem C’nin seçili §7.3.1 düzeni: su soğutmalı prob → kondensat → ilk katı adsorban → filtre → son katı adsorban. Kaynak iki kademeli adsorber arasında filtreyi tarif eder; B.7 şeklinin tek modüllü örneğiyle birebir aynı cihaz iddiası yoktur.')
    notes['Hazırlık'].append('İç prob cam/kuvars/titanyum; uygun PTFE prob yalnız <180 °C koşuluyla değerlendirilir. Prob çıkışından adsorpsiyona cam bağlantı; hortum bağlantı yasaktır. Kesilip laboratuvara verilen iç prob da numune fraksiyonudur.')
    notes['Kaçak kontrolü'].append('§7.3.2: nozül kapalı, örnekleme minimum vakumunda kaçak <%5 normal akış; alternatif yaklaşık 500 hPa boşaltmada basınç artışı + sistem hacmiyle <%5 kaçak hesabıdır. Basınç kararlılığını debi sanma.')
    notes['Örnekleme'] += ['Soğutma suyunu önce aç; suyun prob içinde buharlaşmasını önle. Prob sonrası gaz <40 °C; kondensat kabı ve varsa sıvı impinger buzda. EN 1948 soğutulmuş probunun <20 °C şartı farklı metottur.',
        'İç standart kullanılıyorsa kondensat kabı/yoğuşturucuya uygulanır; dolan kap değiştirilirse yeni kap da işaretlenir ve miktar hesapta kaydedilir. Bu katı adsorbanlı kartta evrensel bir impinger çözeltisi/mL dolumu yoktur.']
    notes['Geri kazanım'].append('§7.3.3: pompayı durdur, soğutma akışkanını boşalt, düzeneği ayır ve probu birkaç kez nicel yıka. Kondensat + yıkamalar kahverengi camda; filtre, katı adsorban, varsa iç prob ve backup ayrıca ekstraksiyon/analize dahildir. İç prob kesilmişse kapalı cam kapta karanlık/soğuk taşı.')
    add('pah_iso11338_c','PAH','ISO 11338-1','2003',
        'Yöntem C — soğutulmuş prob; iki katı adsorban arasında filtre',
        ['D27:8-10,15-17,27-30','D28:10,16-17'],[
            node('probe','probe','Su soğutmalı prob','Cam/kuvars/titanyum iç yüzey; çıkış <40 °C'),
            node('condensate','trap','Kondensat kabı','Kahverengi cam; buz banyosu; yeterli kapasite'),
            node('adsorber1','adsorber','Katı adsorban 1','Seçili iki kademeli düzen; doğrulanmış miktar/kapasite'),
            node('filter','filter','Partikül filtresi','İki adsorpsiyon kademesi arasında; §7.1/7.3.1'),
            node('adsorber2','adsorber','Katı adsorban 2','Son tutma kademesi; hedef bileşiğe uygun'),
            node('dryer','trap','Kurutma kulesi','Adsorpsiyon sonrasında; gaz hacmi/nem planına uygun'),meter],
        ['§7.1 cihaz tasarımına bağlı 0,5–2 m³/saat =8,33–33,33 L/dk; izokinetik ve doğrulanmış adsorban aralığı esas.',
         'Hedef tayin sınırı, beklenen PAH ve fraksiyon geri kazanımıyla planla; bu bölüm evrensel sabit litre vermez.',
         'Soğutulmuş prob sonrasında <40 °C; kondensat/varsa sıvı impinger buzda. Numune koruma T’si ayrı.',
         'Analitik hedef ve gerekli gaz hacmi/proses temsil süresiyle planla; Yöntem A’nın tipik 1,5 saati C’ye zorunlu atanmaz.'],
        notes,pah_gaps,[('Yöntem C / tren / sınırlar / geri kazanım',['D27:15-17,27-30'],'§7.1–7.3; Ek B.1.4'),
        ('Genel koruma / analiz planı',['D27:9','D28:10,16-17'],'§4.2(j); Part 2 HPLC/GC-MS')])
