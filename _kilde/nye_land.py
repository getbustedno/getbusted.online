# Landsider for Finland (finsk /fi/ og finlandssvensk /fi/sv/), Tyskland (/de/) og Irland (/ie/). Lagt til 21. des 2026.
# Brukes av build.py (bare forsiden per land; hjelp og juridiske sider lenker til engelsk, finlandssvensk til svensk).
# Kort og tall fra appens cards.json på v1.0.5 (des 2026). Ingen alkoholord, ingen priser.
# Finland og Tyskland er ikke åpnet i butikkene ennå: merkene sier «Tulossa pian» / «Bald verfügbar» og er ikke lenker.
# Irland og Finland: App Store og Google Play er åpne (21. des). Tyskland: begge fra 21. des.

NEW_LANGS = ['fi', 'fs', 'de', 'ie', 'au', 'is']
# Land som bare har forside (ikke egne sider for festleker, «jeg har aldri» og utdrikningslag)
HOME_ONLY = {'au', 'is'}
HREFLANG = {'fi': 'fi', 'fs': 'sv-FI', 'de': 'de', 'ie': 'en-IE', 'au': 'en-AU', 'is': 'is'}
NEW_HOME = {'fi': '/fi/', 'fs': '/fi/sv/', 'de': '/de/', 'ie': '/ie/', 'au': '/au/', 'is': '/is/'}
# Hjelp og juridiske sider: finsk, tysk og irsk bruker de engelske, finlandssvensk de svenske
FALLBACK = {'fi': 'en', 'fs': 'sv', 'de': 'en', 'ie': 'en', 'au': 'en', 'is': 'en'}
IMPRESSUM = '/de/impressum/'

NEW_COLORS = {'utihatid': '#FF7A3C', 'sommer': '#F2A93B', 'latka': '#4A90E2', 'vappu': '#F2D43D', 'juhannus': '#7CC36A', 'laiva': '#3FA7D6', 'karneval': '#E63946', 'afterski': '#FBD59E'}
NEW_COUNTS = {
 'fi': {'original': 229, 'jul': 178, 'hytta': 176, 'nach': 175, 'latka': 173, 'vappu': 177, 'juhannus': 174, 'laiva': 176},
 'de': {'original': 380, 'jul': 230, 'fotball': 341, 'utdrikning': 176, 'karneval': 181, 'afterski': 190},
 'ie': {'original': 271, 'jul': 193, 'paddys': 178, 'fotball': 176, 'nach': 155, 'utdrikning': 159, 'student': 162},
 'is': {'original': 164, 'jul': 164, 'utihatid': 157},
 'au': {'original': 202, 'sommer': 153, 'fotball': 154, 'nach': 156, 'student': 158, 'utdrikning': 151},
}
NEW_COUNTS['fs'] = NEW_COUNTS['fi']  # finlandssvensk spilles med de samme kortene
NEW_RELEASE = {'karneval': '2027-01-15', 'afterski': '2027-02-01'}

# Omslag i hero: (venstre, høyre)
HERO_COVERS = {'fi': ('cover_jul_fi.jpg', 'cover_hytta_fi.jpg'), 'fs': ('cover_jul_sv.jpg', 'cover_hytta_sv.jpg'),
               'de': ('cover_jul_de.jpg', 'cover_hytta_de.jpg'), 'ie': ('cover_jul_en.jpg', 'cover_hytta_en.jpg'),
               'au': ('cover_sommer_au.jpg', 'cover_fotball_au.jpg'),
               'is': ('cover_jul_is.jpg', 'cover_utihatid.jpg')}
HERO_C = {'is': ('#E0473E', '#FF7A3C'), 'au': ('#F2A93B', '#3DAA6D')}  # glød rundt omslagene når det ikke er jul og hytta
OG_IMG = {'fi': 'og_fi.jpg', 'fs': 'og_fs.jpg', 'de': 'og_de.jpg', 'ie': 'og_ie.jpg', 'au': 'og_au.jpg', 'is': 'og_is.jpg'}
# Skjermbilder fra appen: bare Irland (samme som engelsk). Finsk og tysk har ingen ferdige skjermbilder uten drikketekst.
SHOTS_FROM = {'ie': 'en'}

FLAG_FI = "<svg viewBox='0 0 18 11' width='22' height='13' aria-hidden='true'><rect width='18' height='11' fill='#fff'/><path d='M6.5,0 V11 M0,5.5 H18' stroke='#002F6C' stroke-width='3'/></svg>"
FLAG_DE = "<svg viewBox='0 0 5 3' width='22' height='13' aria-hidden='true'><rect width='5' height='1' fill='#000'/><rect y='1' width='5' height='1' fill='#DD0000'/><rect y='2' width='5' height='1' fill='#FFCE00'/></svg>"
FLAG_IE = "<svg viewBox='0 0 3 2' width='22' height='13' aria-hidden='true'><rect width='1' height='2' fill='#169B62'/><rect x='1' width='1' height='2' fill='#fff'/><rect x='2' width='1' height='2' fill='#FF883E'/></svg>"
FLAG_AU = "<svg viewBox='0 0 60 36' width='22' height='13' aria-hidden='true'><rect width='60' height='36' fill='#012169'/><path d='M0,0 30,18 M30,0 0,18' stroke='#fff' stroke-width='4'/><path d='M0,0 30,18 M30,0 0,18' stroke='#C8102E' stroke-width='1.8'/><path d='M15,0 V18 M0,9 H30' stroke='#fff' stroke-width='6'/><path d='M15,0 V18 M0,9 H30' stroke='#C8102E' stroke-width='3.4'/><g fill='#fff'><circle cx='15' cy='27' r='3.4'/><circle cx='45' cy='6.5' r='2'/><circle cx='45' cy='29' r='2'/><circle cx='37.5' cy='16' r='2'/><circle cx='52' cy='14' r='2'/><circle cx='48' cy='20' r='1.1'/></g></svg>"
FLAG_IS = "<svg viewBox='0 0 25 18' width='22' height='13' aria-hidden='true'><rect width='25' height='18' fill='#02529C'/><path d='M9,0 V18 M0,9 H25' stroke='#fff' stroke-width='4'/><path d='M9,0 V18 M0,9 H25' stroke='#DC1E35' stroke-width='2'/></svg>"
NEW_MADE = {
 'is': ('Skrifað fyrir Ísland, ekki þýtt', FLAG_IS),
 'fi': ('Kirjoitettu Suomeen, ei käännetty', FLAG_FI),
 'fs': ('Skrivet för Finland, inte översatt', FLAG_FI),
 'de': ('Für Deutschland geschrieben, nicht übersetzt', FLAG_DE),
 'ie': ('Written for Ireland, not translated', FLAG_IE),
 'au': ('Written for Australia, not translated', FLAG_AU),
}
NEW_SHOTS_LABEL = {'is': 'Skjámyndir úr appinu', 'fi': 'Kuvia sovelluksesta', 'fs': 'Skärmbilder från appen', 'de': 'Screenshots aus der App', 'ie': 'Screenshots from the app', 'au': 'Screenshots from the app'}

NEW_YEAR = {
 'is': [('original', 'Öll kvöld'), ('jul', 'Nóv-jan'), ('utihatid', 'Verslunarmannahelgin')],
 'fi': [('original', 'Joka ilta'), ('jul', 'Marras-tammi'), ('latka', 'Talvi ja kevät'), ('vappu', 'Huhti-toukokuu'), ('juhannus', 'Kesäkuu'),
        ('laiva', 'Ympäri vuoden'), ('hytta', 'Ympäri vuoden'), ('nach', 'Joka viikonloppu')],
 'fs': [('original', 'Varje kväll'), ('jul', 'Nov-jan'), ('latka', 'Vinter och vår'), ('vappu', 'April-maj'), ('juhannus', 'Juni'),
        ('laiva', 'Hela året'), ('hytta', 'Hela året'), ('nach', 'Varje helg')],
 'de': [('original', 'Jeden Abend'), ('jul', 'Nov-Jan'), ('karneval', 'Jan-Feb'), ('afterski', 'Winter'), ('utdrikning', 'Das ganze Jahr'), ('fotball', 'Spieltag')],
 'ie': [('original', 'Every night'), ('jul', 'Nov-Jan'), ('paddys', 'March'), ('fotball', 'Match day'), ('utdrikning', 'All year'), ('student', 'Term time'), ('nach', 'Every weekend')],
 'au': [('original', 'Every night'), ('sommer', 'Dec-Feb'), ('fotball', 'Match day'), ('student', 'O-Week and semester'), ('utdrikning', 'All year'), ('nach', 'Every weekend')],
}
NEW_YEAR_T = {'is': ('Allt árið', 'Sjá alla pakka'), 'fi': ('Ympäri vuoden', 'Katso kaikki paketit'), 'fs': ('Hela året', 'Se alla paket'), 'de': ('Das ganze Jahr', 'Alle Pakete ansehen'), 'ie': ('All year round', 'See all packs'), 'au': ('All year round', 'See all packs')}

# Heltekortet i hero: ordrett fra cards.json (pekeleken, nivå 1, uten alkohol, sex og spillernavn)
HERO_KORT = {
 'is': [('IS0027', 'pek', 'myndi villast í Smáralind'),
        ('IS0032', 'pek', 'myndi keyra hringinn fyrir eina pylsu'),
        ('IS0025', 'pek', 'segir „þetta reddast“ og lætur svo aðra redda því'),
        ('ISJ0025', 'pek', 'er ekki enn búinn að kaupa neina jólagjöf'),
        ('ISJ0024', 'pek', 'færi beint í jólaköttinn'),
        ('ISU0025', 'pek', 'tekur með sér gítar og kann þrjú lög'),
        ('ISU0028', 'pek', 'myndi bjarga lundapysju og skíra hana')],
 'fi': [('FI0063', 'pek', 'heittää niin paljon löylyä, että kaikki pakenevat saunasta'),
        ('FI0306', 'pek', 'on varmasti nuollut jäätä ainakin kerran'),
        ('FI0374', 'pek', 'katsoo Linnan juhlat alusta loppuun ja pisteyttää kättelyt'),
        ('FI0510', 'pek', 'lämmittää saunan aina liian kuumaksi'),
        ('FI0166', 'pek', 'voittaisi eukonkannon MM-kisat'),
        ('FI0252', 'pek', 'tietää lätkästä vähiten mutta huutaa kovimmin'),
        ('FI0368', 'pek', 'itkee aina Lumiukon lopussa')],
 'fs': [('FI0063', 'pek', 'kastar så mycket löyly att alla flyr ur bastun'),
        ('FI0306', 'pek', 'har garanterat slickat på isen minst en gång'),
        ('FI0374', 'pek', 'ser hela Slottsbalen och sätter poäng på handskakningarna'),
        ('FI0510', 'pek', 'eldar alltid bastun för varm'),
        ('FI0166', 'pek', 'skulle vinna VM i kärringbärning'),
        ('FI0252', 'pek', 'kan minst om hockey men skriker högst'),
        ('FI0175', 'pek', 'pratar svenska med mamma och finska med alla andra')],
 'de': [('DE0066', 'pek', 'am ehesten auf der Party als Erstes den Hund vom Gastgeber findet'),
        ('DEJ0040', 'pek', 'am ehesten die Weihnachtsdeko schon im Oktober aufhängt'),
        ('DEJ0037', 'pek', 'am ehesten «Kevin allein zu Haus» mitsprechen kann'),
        ('DE0231', 'pek', 'am ehesten im Urlaub Socken in Sandalen trägt'),
        ('DE0296', 'pek', 'am ehesten auf jeden Ragebait reinfällt'),
        ('DEA0061', 'pek', 'am ehesten nach dem Urlaub monatelang von «der Hütte» erzählt'),
        ('DEK0058', 'pek', 'am ehesten ein Gruppenkostüm vorschlägt und dann als Einziger nicht mitmacht')],
 'ie': [('IEJ0053', 'pek', 'would spend Christmas in Australia and post about it all day'),
        ('IEF0045', 'pek', 'knows the least about the rules but shouts the loudest'),
        ('IE0084', 'pek', 'is most likely to start a fight about which county is best'),
        ('IEJ0049', 'pek', 'would do the Christmas Day swim'),
        ('IEP0045', 'pek', 'could fool a tourist into believing anything'),
        ('IES0058', 'pek', 'would go on Erasmus and never come back'),
        ('IEU0057', 'pek', "would get on with the bride's Mammy best")],
 'au': [('AU0052', 'pek', 'would fight a bin chicken for a hot chip'),
        ('AU0046', 'pek', 'would bring a salad to a barbecue and defend it'),
        ('AU0044', 'pek', 'would ring triple zero over a huntsman'),
        ('AU0042', 'pek', 'would be first to start the Nutbush'),
        ('AUB0024', 'pek', 'would buy an inflatable flamingo and lose it by lunch'),
        ('AUF0023', 'pek', 'would get beaten by a kid at backyard cricket'),
        ('AUU0023', 'pek', 'would get married in thongs')],
}
HERO_HEAD = {'is': {'pek': 'Á þremur - bendið á þann sem'}, 'fi': {'pek': 'Kolmesta - osoita sitä, joka'}, 'fs': {'pek': 'På tre - peka på den som'},
             'de': {'pek': 'Auf drei - zeigt auf die Person, die'}, 'ie': {'pek': 'On three, point at the one who'}, 'au': {'pek': 'On three, point at the one who'}}
HERO_FOOT = {'is': 'Sá sem fær flesta fingur fær 2 stig', 'fi': 'Se, joka saa eniten sormia, saa 2 pistettä', 'fs': 'Den med flest pekningar får 2 poäng',
             'de': 'Wer die meisten Finger abbekommt, bekommt 2 Punkte', 'ie': 'Whoever gets the most fingers gets 2 points', 'au': 'Whoever gets the most fingers gets 2 points'}

# Eksempelkort (fra cards.json, nivå 1, uten alkohol). Navnene er oppdiktet.
PK = {'is': 'Á þremur - bendið á þann sem', 'fi': 'Kolmesta - osoita sitä, joka', 'fs': 'På tre - peka på den som', 'de': 'Auf drei - zeigt auf die Person, die', 'ie': 'On three, point at the one who', 'au': 'On three, point at the one who'}
NEW_SAMPLES = {
 'is': dict(k='Smakk', h=('Spil úr ', 'appinu'), lead='Nokkur spil úr pökkunum. Nöfnin í leiknum eru nöfnin á ykkur.',
  cards=[('original', 'Original', PK['is'], 'segir „þetta reddast“ og lætur svo aðra redda því'),
         ('jul', 'Jól og áramót', PK['is'], 'strengir sama áramótaheitið á hverju ári'),
         ('utihatid', 'Útihátíð', PK['is'], 'fær lánað allt og kom bara með tannbursta'),
         ('original', 'Original', PK['is'], 'er skyldur flestum á Íslandi og veit af því'),
         ('jul', 'Jól og áramót', 'Sannleikur', 'Eydís: hver hérna gefur verstu gjafirnar?'),
         ('utihatid', 'Útihátíð', 'Sannleikur', 'Hilmir: hver hérna væri versti tjaldfélaginn og hvers vegna?'),
         ('original', 'Original', 'Sannleikur', 'Sunneva: hvaða lygi segir þú oftast?')]),
 'fi': dict(k='Maistiaisia', h=('Kortteja ', 'sovelluksesta'), lead='Pieni otos paketeista. Nimet vaihtuvat teidän porukkaanne.',
  cards=[('original', 'Original', PK['fi'], 'istuisi Linnan juhlissa väärässä pöydässä koko illan huomaamatta'),
         ('jul', 'Joulu', PK['fi'], 'katsoo Linnan juhlat alusta loppuun ja pisteyttää kättelyt'),
         ('hytta', 'Mökki', PK['fi'], 'lämmittää saunan aina liian kuumaksi'),
         ('latka', 'Lätkä', PK['fi'], 'tietää lätkästä vähiten mutta huutaa kovimmin'),
         ('laiva', 'Laiva', PK['fi'], 'kertoo jokaiselle laivalla, että on ”käynyt täällä sata kertaa”'),
         ('juhannus', 'Juhannus', 'Totuus', 'Aino: mikä on huonoin sää, jossa olet viettänyt juhannusta?'),
         ('hytta', 'Mökki', 'Salainen tehtävä', 'Saa joku kertomaan avantotarinan ennen seuraavaa noppaa.')]),
 'fs': dict(k='Smakprov', h=('Kort från ', 'appen'), lead='Ett litet urval ur paketen. Namnen byts mot ert gäng.',
  cards=[('original', 'Original', PK['fs'], 'skulle sitta vid fel bord på Slottsbalen hela kvällen utan att märka det'),
         ('jul', 'Jul', PK['fs'], 'ser hela Slottsbalen och sätter poäng på handskakningarna'),
         ('hytta', 'Stugan', PK['fs'], 'eldar alltid bastun för varm'),
         ('latka', 'Lätkä', PK['fs'], 'kan minst om hockey men skriker högst'),
         ('laiva', 'Båten', PK['fs'], 'säger till alla på båten att hen ”åkt hundra gånger”'),
         ('juhannus', 'Midsommar', 'Sanning', 'Ebba: vilket är det sämsta vädret du firat midsommar i?'),
         ('hytta', 'Stugan', 'Hemligt uppdrag', 'Få någon att berätta en vakbadshistoria före nästa tärning.')]),
 'de': dict(k='Kostproben', h=('Karten aus ', 'der App'), lead='Eine kleine Auswahl aus den Paketen. Die Namen werden gegen eure ausgetauscht.',
  cards=[('original', 'Original', PK['de'], 'am ehesten auf der Party als Erstes den Hund vom Gastgeber findet'),
         ('jul', 'Weihnachten', PK['de'], 'am ehesten beim Wichteln das teuerste Geschenk kauft und sich dann beschwert'),
         ('fotball', 'Fußball', PK['de'], 'der lauteste Trainer an der Seitenlinie der ganzen Kreisliga wäre'),
         ('karneval', 'Karneval', PK['de'], 'am ehesten die Kamelle für die Kinder einsammelt und selbst isst'),
         ('original', 'Original', PK['de'], 'am ehesten bei Kleinanzeigen abgezockt wird'),
         ('fotball', 'Fußball', 'Wahrheit', 'Jonas: Wer hier wäre der schlechteste Trainer?'),
         ('original', 'Original', 'Geheimmission', 'Bring jemanden dazu, «Digga» zu sagen, bevor gewürfelt wird.')]),
 'ie': dict(k='A taste', h=('Cards from ', 'the app'), lead='A few picks from the Irish packs. The names get swapped for your crew.',
  cards=[('original', 'Original', PK['ie'], 'is most likely to start a fight about which county is best'),
         ('jul', 'Christmas', PK['ie'], 'would do the Christmas Day swim'),
         ('paddys', "Paddy's Day", PK['ie'], 'could fool a tourist into believing anything'),
         ('fotball', 'Football', PK['ie'], 'supports a Premier League team and has never been to England'),
         ('utdrikning', 'Stag & Hen', PK['ie'], "would get on with the bride's Mammy best"),
         ('jul', 'Christmas', 'Truth', "Siobhán: what's the worst present you've ever got, and who gave it?"),
         ('paddys', "Paddy's Day", 'Truth', "Cian: what's the most ridiculous thing a tourist has asked you?")]),
 'au': dict(k='A taste', h=('Cards from ', 'the app'), lead='A few picks from the Aussie packs. The names get swapped for your crew.',
  cards=[('original', 'Original', PK['au'], 'would ring triple zero over a huntsman'),
         ('sommer', 'Summer', PK['au'], 'would come home from the beach with half of it'),
         ('fotball', 'Footy', PK['au'], 'knows the least about footy and shouts the loudest'),
         ('student', 'Uni', PK['au'], 'would live off free barbecues for a whole semester'),
         ('utdrikning', 'Bucks & Hens', PK['au'], 'would plan a hens like a military operation'),
         ('nach', 'Kick-ons', 'Truth', "Tahlia: what's your signature move at 4am?"),
         ('original', 'Original', 'Truth', "Banjo: what's the worst reason you've ever given for a sickie?")]),
}

# Felles for alle nye sider (samme oppbygning som en/sv/da i build.py)
def _u(**kw):
    base = dict(calK='', calH=('', ''), calLead='', calList=[], plusTag='', faqCal=('', ''))
    base.update(kw)
    return base

NEW_T = {}

NEW_T['fi'] = dict(
  path='/fi/', lang='fi', title='Bilepeli aikuisille puhelimeen, 2-30 pelaajaa - Get Busted',
  desc='Bilepeli aikuisille (18+): yksi puhelin, yksi lukija, 2-30 pelaajaa. Yli 1 400 korttia bileisiin, mökille, vappuun ja laivalle, suomeksi ja ruotsiksi.',
  og='Yksi lukija, yli 1 400 korttia ja paketti joka kauteen. iPhonelle ja Androidille.',
  nav=[('#how', 'Näin pelaat'), ('#packs', 'Paketit'), ('#faq', 'Kysymykset')], download='Lataa',
  lead='Yksi pitää puhelinta ja lukee ääneen. Muut katsovat toisiaan, eivät ruutua. Yksi peli koko vuodeksi: paketit pikkujouluihin, mökille, vappuun, juhannukseen, laivalle ja lätkäiltoihin. Jokainen kortti on sekä suomeksi että ruotsiksi.',
  soonTo='Tulossa pian', note='Täysi-ikäisille (18+). Alkoholiton tila on aina mukana.',
  howK='Näin pelaat', howH='Valmiina 20 sekunnissa',
  steps=[('Kirjoita porukka', '2-30 pelaajaa. Nimet tulevat suoraan kortteihin, joten kukaan ei pääse piiloon.'),
         ('Valitse paketit ja taso', 'Mieto, Rohkea tai Get Fu**ed. Tasot rakentuvat toistensa päälle. Pelatkaa yksin, pareittain tai Punainen vastaan Sininen.'),
         ('Lue ääneen ja pelaa', 'Lukija lukee kortit. Noppa, käänteet ja Rapid-kierrokset tulevat itsestään.')],
  featK='Enemmän kuin kortteja', featH='Asioita, joihin vain puhelin pystyy',
  feats=[('Suomeksi ja ruotsiksi', 'Jokainen kortti on kirjoitettu molemmilla kielillä. Vaihda kieltä kortin kulmasta kesken pelin.'),
         ('Käänteet', 'Osa korteista kääntyy, kun ne on luettu. Se, mikä näytti turvalliselta, ei olekaan.'),
         ('Rapid', 'Viisi sormea ylös. Väitteitä tulee peräkkäin. Ensimmäisenä pudonnut häviää.'),
         ('Salaiset tehtävät', 'Puhelin menee yhdelle pelaajalle, joka saa tehtävän, josta vain hän tietää.'),
         ('Joukkuepeli', 'Kiinteät parit tai Punainen vastaan Sininen. Sovellus pitää kirjaa pisteistä.'),
         ('Kertoimet', '”Millä kertoimella sinä ...?” Lasketaan alaspäin ja sanotaan numero yhtä aikaa.'),
         ('Iso teksti', 'Isommat kirjaimet, joita on helppo lukea ääneen hämärässäkin. Vaihda Aa-napista kesken pelin.'),
         ('Ilta numeroina', 'Pelin jälkeen: kuka jäi eniten kiinni, montako korttia ja Rapid-kierrosta. Valmiina jaettavaksi.')],
  packsK='Paketit', packsH='Jokaiseen tilaisuuteen, ympäri vuoden',
  packsLead='Pikkujouluista juhannukseen ja laivareissuun. Jokainen paketti on kirjoitettu suomalaiselle porukalle, ja kauteen sopiva paketti on aina ensimmäisenä. Kokeile 5 korttia mistä tahansa paketista ennen kuin ostat.',
  packs=[('original', 'cover_original.jpg', 'Original', '50 ilmaista korttia joka ilta', None),
         ('jul', 'cover_jul_fi.jpg', 'Joulu ja uusivuosi', 'Pikkujoulut, jouluaatto ja keskiyö', None),
         ('hytta', 'cover_hytta_fi.jpg', 'Mökki', 'Sauna, laituri ja ei kenttää', None),
         ('nach', 'cover_nach_fi.jpg', 'Jatkot', 'Kello on kolme', None)],
  specialsK='', specialsH='',
  specials=[('latka', 'cover_latka.jpg', 'Lätkä', 'Leijonat, Liiga ja MM-kevät', None),
            ('vappu', 'cover_vappu.jpg', 'Vappu', 'Lakki, munkit ja Kaivopuisto', None),
            ('juhannus', 'cover_juhannus.jpg', 'Juhannus', 'Kokko, sauna ja hyttyset', None),
            ('laiva', 'cover_laiva.jpg', 'Laiva', 'Ruotsinlaiva ja karaoke', None)],
  soon='Tulossa pian',
  prices=[('Ilmainen', '50 korttia Originalista joka ilta. Ei rekisteröitymistä.'),
          ('Yksi paketti', 'Teemapaketti tai Get Fu**ed -taso kaikkiin paketteihin. Kertaosto.'),
          ('Iltapaketti', 'Yksi valitsemasi paketti + Get Fu**ed -taso, edullisemmin kuin erikseen.'),
          ('Busted+', 'Koko sovellus: kaikki paketit, myös tulevat, Get Fu**ed -taso ja rajaton Original. Maksa kerran, ei tilausta.')],
  respK='Pelaa fiksusti', respH='Tehty hyvään iltaan',
  resp=[('Alkoholiton', 'Sama peli pisteillä. Kaikki voivat olla mukana.'), ('Tauot', 'Vesitauot ja hengähdystauot tulevat matkan varrella.'),
        ('Ohita', 'Korttia saa aina ohittaa. Aina.'), ('18+', 'Tehty aikuisille. Porukka valitsee tason.')],
  faqK='Kysymykset', faqH='Usein kysyttyä',
  faq=[('Onko se ilmainen?', 'Kyllä. Saat 50 korttia Originalista ilmaiseksi joka ilta. Teemapaketit ovat kertaostoja, ja Busted+ avaa koko sovelluksen yhdellä maksulla. Ei tilausta.'),
       ('Voivatko kaikki olla mukana?', 'Kyllä. Alkoholittomassa tilassa kaikki muuttuu pisteiksi, ja korttia saa aina ohittaa.'),
       ('Montako voi pelata?', '2-30. Isot porukat saavat enemmän kortteja, jotka koskevat kaikkia yhtä aikaa.'),
       ('Suomeksi vai ruotsiksi?', 'Molemmilla. Valitse Suomi tai Svenska aloitusnäytöltä, ja vaihda kieltä kesken pelin kortin kulman FI/SV-napista.'),
       ('Voiko pelata joukkueina?', 'Kyllä. Valitse parit tai kaksi joukkuetta, Punainen vastaan Sininen, kun aloitatte pelin. Sovellus laskee pisteet.'),
       ('Mistä saan sen?', 'Hae ”Get Busted” App Storesta (iPhone) tai Google Playsta (Android), tai napauta painiketta sivun yläosassa.')],
  help='Ohjeet', privacy='Tietosuoja', contact='Yhteystiedot', foot='Täysi-ikäisille (18+)',
  terms='Käyttöehdot', cookies='Evästeet', buy='Ostot ja palautukset', skip='Siirry sisältöön', orgno='Org. nro', country='Norja',
  u=_u(h1=('Bilepeli, joka ', 'vie', ' illan'),
       stats=[('1 400+', 'korttia'), ('8', 'pakettia ympäri vuoden'), ('2-30', 'pelaajaa'), ('FI + SV', 'jokainen kortti')],
       shots=[], groups=['Mukana alusta asti', 'Tulossa', 'Vain Suomessa'], cards='korttia', freeCards='50 ilmaista korttia joka ilta',
       priceK='Ostaminen', priceH=('Maksa kerran. ', 'Ei tilausta.')),
)

NEW_T['fs'] = dict(
  path='/fi/sv/', lang='fs', title='Partyspel för vuxna i Finland, på svenska - Get Busted',
  desc='Partyspel för vuxna 18+: en telefon, en läsare och 2-30 spelare. Över 1 400 kort till stugan, vappen och Sverigebåten, på finlandssvenska och finska.',
  og='En läsare, över 1 400 kort och ett paket för varje säsong. För iPhone och Android.',
  nav=[('#how', 'Så funkar det'), ('#packs', 'Paket'), ('#faq', 'Frågor')], download='Ladda ner',
  lead='En person håller i telefonen och läser högt. Resten tittar på varandra, inte på en skärm. Ett spel för hela året: paket till lillajulen, stugan, vappen, midsommar, båten och hockeykvällarna. Varje kort finns på både svenska och finska.',
  soonTo='Snart i', note='För vuxna 18+. Alkoholfritt läge finns alltid med.',
  howK='Så funkar det', howH='Igång på 20 sekunder',
  steps=[('Skriv in gänget', '2 till 30 spelare. Namnen hamnar direkt på korten, så ingen kan gömma sig.'),
         ('Välj paket och nivå', 'Mild, Fräck eller Get Fu**ed. Nivåerna bygger på varandra. Spela var för sig, i fasta duos eller Röd mot Blå.'),
         ('Läs högt och kör', 'Läsaren läser korten. Tärningen, twistarna och Rapid-rundorna dyker upp av sig själva.')],
  featK='Mer än bara kort', featH='Sånt bara en telefon kan',
  feats=[('Svenska och finska', 'Varje kort är skrivet på båda språken. Byt språk i hörnet av kortet mitt i spelet.'),
         ('Twistar', 'Vissa kort vänds efter att de lästs upp. Det som såg säkert ut är det inte.'),
         ('Rapid', 'Fem fingrar upp. Påståenden i rad. Den som åker ut först förlorar.'),
         ('Hemliga uppdrag', 'Telefonen går till en spelare som får ett uppdrag bara hen känner till.'),
         ('Lagspel', 'Fasta duos eller Röd mot Blå. Appen håller koll på poängen.'),
         ('Odds', '”Vad är oddsen att du ...?” Ni räknar ner och säger en siffra samtidigt.'),
         ('Stor text', 'Större bokstäver som är lätta att läsa högt, även i ett mörkt rum. Byt med Aa mitt i spelet.'),
         ('Kvällen i siffror', 'Efter spelet: vem som blev mest busted, antal kort och Rapid-rundor. Klart att dela.')],
  packsK='Paket', packsH='Ett för varje tillfälle, hela året',
  packsLead='Från lillajulen till midsommar och Sverigebåten. Varje paket är skrivet för gäng i Finland, och paketet som passar säsongen ligger alltid först. Testa 5 kort ur valfritt paket innan du köper.',
  packs=[('original', 'cover_original.jpg', 'Original', '50 gratis kort varje kväll', None),
         ('jul', 'cover_jul_sv.jpg', 'Jul och nyår', 'Lillajul, julafton och tolvslaget', None),
         ('hytta', 'cover_hytta_sv.jpg', 'Stugan', 'Bastun, bryggan och noll täckning', None),
         ('nach', 'cover_nach_sv.jpg', 'Efterfest', 'Klockan är tre', None)],
  specialsK='', specialsH='',
  specials=[('latka', 'cover_latka.jpg', 'Lätkä', 'Lejonen, Liiga och VM-våren', None),
            ('vappu', 'cover_vappu_fs.jpg', 'Vappen', 'Mössan, munkarna och Brunnsparken', None),
            ('juhannus', 'cover_juhannus_fs.jpg', 'Midsommar', 'Brasan, bastun och myggen', None),
            ('laiva', 'cover_laiva_fs.jpg', 'Båten', 'Sverigebåten och karaoke', None)],
  soon='Kommer snart',
  prices=[('Gratis', '50 kort ur Original varje kväll. Ingen registrering.'),
          ('Ett paket', 'Ett temapaket, eller Get Fu**ed-nivån i alla paket. Engångsköp.'),
          ('Kvällspaket', 'Ett valfritt paket + Get Fu**ed-nivån, billigare än att köpa dem var för sig.'),
          ('Busted+', 'Hela appen: alla paket, även kommande, Get Fu**ed-nivån och obegränsat Original. Betala en gång, ingen prenumeration.')],
  respK='Spela smart', respH='Gjort för en bra kväll',
  resp=[('Alkoholfritt', 'Samma spel med poäng. Alla kan vara med.'), ('Pauser', 'Vattenpauser och andningspauser dyker upp längs vägen.'),
        ('Stå över', 'Du får alltid stå över ett kort. Alltid.'), ('18+', 'Gjort för vuxna. Gänget väljer nivån.')],
  faqK='Frågor', faqH='Vanliga frågor',
  faq=[('Är det gratis?', 'Ja. Du får 50 kort ur Original gratis varje kväll. Temapaketen är engångsköp, och Busted+ låser upp hela appen med en betalning. Ingen prenumeration.'),
       ('Kan alla vara med?', 'Ja. I alkoholfritt läge blir allt poäng, och det är alltid okej att stå över ett kort.'),
       ('Hur många kan spela?', '2 till 30. Stora gäng får fler kort som gäller alla samtidigt.'),
       ('Svenska eller finska?', 'Båda. Välj Suomi eller Svenska på startskärmen, och byt språk mitt i spelet med FI/SV i hörnet av kortet.'),
       ('Kan vi spela i lag?', 'Ja. Välj duos eller två lag, Röd mot Blå, när ni startar spelet. Appen räknar poängen.'),
       ('Var laddar jag ner den?', 'Sök på «Get Busted» i App Store (iPhone) eller Google Play (Android), eller tryck på knappen högst upp på sidan.')],
  help='Hjälp', privacy='Integritet', contact='Kontakt', foot='För vuxna 18+',
  terms='Villkor', cookies='Cookies', buy='Köp och återbetalning', skip='Hoppa till innehållet', orgno='Org.nr', country='Norge',
  u=_u(h1=('Partyspelet som ', 'tar över', ' kvällen'),
       stats=[('1 400+', 'kort'), ('8', 'paket för hela året'), ('2-30', 'spelare'), ('SV + FI', 'varje kort')],
       shots=[], groups=['Med från start', 'Kommer snart', 'Bara i Finland'], cards='kort', freeCards='50 gratis kort varje kväll',
       priceK='Köp', priceH=('Betala en gång. ', 'Ingen prenumeration.')),
)

NEW_T['de'] = dict(
  path='/de/', lang='de', title='Partyspiel-App für Erwachsene ab 18 - Get Busted',
  desc='Partyspiel ab 18: ein Handy, eine Person liest vor, 2-30 spielen mit. Über 1.400 deutsche Karten für WG-Party, Silvester, Karneval, JGA und Spieleabend.',
  og='Eine Person liest vor, über 1.400 Karten und ein Paket für jede Jahreszeit. Für iPhone und Android.',
  nav=[('#how', "So geht's"), ('#packs', 'Pakete'), ('#faq', 'FAQ')], download='Laden',
  lead='Eine Person hält das Handy und liest vor. Alle anderen schauen sich an, nicht auf einen Bildschirm. Ein Spiel für das ganze Jahr: Pakete für die Weihnachtsfeier, Silvester, Karneval, Après-Ski, den JGA und jeden Freitag dazwischen. Das Paket, das gerade passt, steht immer vorne.',
  soonTo='Bald im', note='Für Erwachsene ab 18. Der alkoholfreie Modus ist immer dabei.',
  howK="So geht's", howH='Startklar in 20 Sekunden',
  steps=[('Crew eintragen', '2 bis 30 Leute. Die Namen landen direkt auf den Karten, also kann sich niemand verstecken.'),
         ('Pakete und Level wählen', 'Mild, Frech oder Get Fu**ed. Die Level bauen aufeinander auf. Jeder für sich, in festen Duos oder Rot gegen Blau.'),
         ('Laut vorlesen und spielen', 'Eine Person liest vor. Würfel, Twists und Rapid-Runden kommen von selbst.')],
  featK='Mehr als nur Karten', featH='Was nur ein Handy kann',
  feats=[('Für Deutschland geschrieben', 'Wichteln, Kreisliga, Kamelle und Kleinanzeigen. Die Karten sind auf Deutsch geschrieben, nicht übersetzt.'),
         ('Twists', 'Manche Karten drehen sich um, nachdem sie vorgelesen wurden. Was sicher aussah, ist es nicht.'),
         ('Rapid', 'Fünf Finger hoch. Aussagen am laufenden Band. Wer zuerst raus ist, verliert.'),
         ('Geheime Missionen', 'Das Handy geht an eine Person, die eine Mission bekommt, von der nur sie weiß.'),
         ('Teamspiel', 'Feste Duos oder Rot gegen Blau. Die App zählt mit.'),
         ('Quoten', '„Wie stehen die Chancen, dass du ...?“ Ihr zählt runter und sagt gleichzeitig eine Zahl.'),
         ('Große Schrift', 'Größere Buchstaben, die man auch im dunklen Raum gut vorlesen kann. Mit Aa mitten im Spiel umschalten.'),
         ('Der Abend in Zahlen', 'Am Ende: wer am meisten busted wurde, wie viele Karten und Rapid-Runden. Zum Teilen.')],
  packsK='Pakete', packsH='Eins für jeden Anlass, das ganze Jahr',
  packsLead='Von der Weihnachtsfeier bis zum Rosenmontag. Jedes Paket hat eigene deutsche Karten, und das Paket, das zur Jahreszeit passt, steht immer vorne. Probier 5 Karten aus jedem Paket, bevor du kaufst.',
  packs=[('original', 'cover_original.jpg', 'Original', '50 Karten jeden Abend kostenlos', None),
         ('jul', 'cover_jul_de.jpg', 'Weihnachten & Silvester', 'Weihnachtsfeier und Mitternacht', None),
         ('fotball', 'cover_fotball_de.jpg', 'Fußball', 'Spieltag und Tipprunden-Drama', None),
         ('utdrikning', 'cover_utdrikning_de.jpg', 'JGA', 'Für die Person, die heiratet', None),
         ('afterski', 'cover_afterski_de.jpg', 'Après-Ski', 'Hütte, Piste und Lift', True)],
  specialsK='', specialsH='',
  specials=[('karneval', 'cover_karneval.jpg', 'Karneval', 'Kostüm, Kamelle und Rosenmontag', True)],
  soon='Kommt bald',
  prices=[('Kostenlos', '50 Karten aus Original jeden Abend. Ohne Anmeldung.'),
          ('Ein Paket', 'Ein Themenpaket oder das Get-Fu**ed-Level für alle Pakete. Einmalkauf.'),
          ('Party-Pack', 'Ein Paket deiner Wahl + das Get-Fu**ed-Level, günstiger als einzeln.'),
          ('Busted+', 'Die ganze App: alle Pakete, auch künftige, das Get-Fu**ed-Level und Original ohne Limit. Einmal zahlen, kein Abo.')],
  respK='Clever spielen', respH='Gemacht für einen guten Abend',
  resp=[('Alkoholfrei', 'Dasselbe Spiel mit Punkten. Alle können mitmachen.'), ('Pausen', 'Wasserpausen und Verschnaufpausen kommen zwischendurch.'),
        ('Überspringen', 'Jede Karte darf übersprungen werden. Immer.'), ('18+', 'Für Erwachsene gemacht. Ihr wählt das Level.')],
  faqK='Fragen', faqH='Häufige Fragen',
  faq=[('Ist es kostenlos?', 'Ja. Jeden Abend gibt es 50 Karten aus Original kostenlos. Themenpakete sind Einmalkäufe, und Busted+ schaltet die ganze App mit einer Zahlung frei. Kein Abo.'),
       ('Können alle mitmachen?', 'Ja. Im alkoholfreien Modus wird alles zu Punkten, und jede Karte darf übersprungen werden.'),
       ('Wie viele können mitspielen?', '2 bis 30. Große Gruppen bekommen mehr Karten, die für alle gleichzeitig gelten.'),
       ('Können wir in Teams spielen?', 'Ja. Wählt beim Start Duos oder zwei Teams, Rot gegen Blau. Die App zählt die Punkte.'),
       ('Welche Sprachen?', 'Deutsch, Englisch, Schwedisch, Dänisch, Norwegisch und Finnisch, jeweils mit eigenen Karten. Die Sprache wählst du auf dem Startbildschirm.'),
       ('Wo bekomme ich die App?', 'Such nach „Get Busted“ im App Store (iPhone) oder bei Google Play (Android), oder tipp oben auf der Seite auf den Button.')],
  help='Hilfe', privacy='Datenschutz', contact='Kontakt', foot='Ab 18',
  terms='Nutzungsbedingungen', cookies='Cookies', buy='Käufe und Erstattung', skip='Zum Inhalt springen', orgno='Org.-Nr.', country='Norwegen',
  impressum='Impressum',
  u=_u(h1=('Das Partyspiel, das ', 'den Abend', ' übernimmt'),
       stats=[('1.400+', 'Karten auf Deutsch'), ('6', 'Pakete fürs ganze Jahr'), ('2-30', 'Leute'), ('Kostenlos', 'loslegen')],
       shots=[], groups=['Zum Start dabei', 'Kommt bald', 'Nur in Deutschland'], cards='Karten', freeCards='50 Karten jeden Abend kostenlos',
       priceK='Kaufen', priceH=('Einmal zahlen. ', 'Kein Abo.')),
)

NEW_T['ie'] = dict(
  path='/ie/', lang='ie', title='Irish party game app for adults, 2-30 players - Get Busted',
  desc="Party game app for adults 18+: one phone, one reader, 2-30 players. 1,200+ cards written for Ireland, for the gaff, hens and stags, GAA nights and Paddy's Day.",
  og='One reader, 1,200+ Irish cards and a pack for every season. For iPhone and Android.',
  nav=[('#how', 'How it works'), ('#packs', 'Packs'), ('#faq', 'FAQ')], download='Download',
  lead="One reader holds the phone. Everyone else looks at each other, not at a screen. One game for the whole year: Irish packs for Christmas, Paddy's Day, the stag or hen, match day, college and the afters. The pack that fits right now is always first.",
  soonTo='Coming soon to', note='For adults 18+. Alcohol-free mode is always included.',
  howK='How it works', howH='Ready in 20 seconds',
  steps=[('Add your crew', '2 to 30 players. Names go straight onto the cards, so nobody gets to hide.'),
         ('Pick packs and level', 'Mild, Cheeky or Get Fu**ed. The levels stack, so Get Fu**ed has the lot. Play solo, in fixed duos or Red vs Blue.'),
         ('Read out loud and play', 'The reader reads the cards. The dice, the twists and the Rapid rounds show up on their own.')],
  featK='More than just cards', featH='Things only a phone can do',
  feats=[('Written for Ireland', 'The county jersey, the Mammy, Stephen\'s Day and the craic. Irish cards, not British ones with a shamrock on top.'),
         ('Twists', "Some cards flip after they're read out. What you thought was safe, isn't."),
         ('Rapid', 'Five fingers up. Statements back to back. First one out loses.'),
         ('Secret missions', 'The phone goes to one player, who gets a mission only they know about.'),
         ('Team play', 'Play in fixed duos or Red vs Blue. Team duels along the way, and the app keeps the score.'),
         ('Odds', '"What are the odds you ...?" You both count down and say a number at the same time.'),
         ('Big text', 'Larger letters that are easy to read out loud, even in a dark room. Switch with Aa mid-game.'),
         ('The night in numbers', 'After the game: the most busted player, cards played and Rapid rounds. Ready to share.')],
  packsK='Packs', packsH='One for every occasion, all year round',
  packsLead="From the Twelve Pubs to Paddy's Day. Every pack below has its own Irish cards, written for Irish crews, and the pack that fits the season is always first. Try 5 cards from any pack for free before you buy.",
  packs=[('original', 'cover_original.jpg', 'Original', '50 free cards every night', None),
         ('jul', 'cover_jul_en.jpg', 'Christmas & New Year', "The Twelve Pubs and Stephen's Day", None),
         ('fotball', 'cover_fotball_en.jpg', 'Football', 'GAA, rugby and the county jersey', None),
         ('utdrikning', 'cover_utdrikning_en.jpg', 'Stag & Hen', 'Carlingford, Kilkenny or Krakow', None),
         ('nach', 'cover_nach_en.jpg', 'Afterparty', 'The club\'s closed, someone has a gaff', None),
         ('student', 'cover_student.jpg', 'Student', 'Freshers\', RAG Week and the SU', None)],
  specialsK='', specialsH='',
  specials=[('paddys', 'cover_paddys.jpg', "Paddy's Day", 'The parade, the session and the day after', True)],
  soon='Coming soon',
  prices=[('Free', '50 cards from Original every night. No sign-up.'),
          ('One pack', 'Per theme pack, or the Get Fu**ed level across every pack. One-time purchase.'),
          ('Night Pack', 'One pack of your choice + the Get Fu**ed level, for less than buying them separately.'),
          ('Busted+', 'The whole app: every pack, including future ones, the Get Fu**ed level and unlimited Original. Pay once, no subscription.')],
  respK='Play smart', respH='Made for a good night',
  resp=[('Alcohol-free', 'The same game with points. Everyone can join.'), ('Breaks', 'Water breaks and breathers turn up along the way.'),
        ('Skip', 'You can always skip a card. Always.'), ('18+', 'Made for adults. Your crew picks the level.')],
  faqK='Questions', faqH='FAQ',
  faq=[('Is it free?', 'Yes. You get 50 cards from Original for free every night. Theme packs are one-time purchases, the Night Pack gets you one pack plus the Get Fu**ed level, and Busted+ unlocks the whole app with one payment. No subscription.'),
       ('Can everyone join?', 'Yes. In alcohol-free mode everything becomes points, and you can always skip a card.'),
       ('How many can play?', 'From 2 to 30. Big groups get more cards that apply to everyone at once.'),
       ('How do I get the Irish cards?', 'Pick Ireland on the start screen. Phones set to English (Ireland) or Irish start there by themselves.'),
       ('Can we play in teams?', 'Yes. Pick duos or two teams, Red vs Blue, when you set up the game. The app keeps the score.'),
       ('Where do I get it?', 'Search for "Get Busted" in the App Store (iPhone) or on Google Play (Android), or tap the button at the top of the page.')],
  help='Help', privacy='Privacy', contact='Contact', foot='Adults 18+',
  terms='Terms of use', cookies='Cookies', buy='Purchases & refunds', skip='Skip to content', orgno='Org. no.', country='Norway',
  u=_u(h1=('The party game that ', 'runs the night', ''),
       stats=[('1,200+', 'Irish cards'), ('7', 'packs for every season'), ('2-30', 'players'), ('Free', 'to get started')],
       shots=['Team play', 'Twists', 'Rapid', 'Odds', 'Big text'], groups=['Out now', 'Coming soon', 'Only in Ireland'], cards='cards', freeCards='50 free cards every night',
       priceK='Buying', priceH=('Pay once. ', 'No subscription.')),
)

NEW_T['au'] = dict(
  path='/au/', lang='au', title='Aussie party game app for adults, 2-30 players - Get Busted',
  desc='Party game app for adults 18+: one phone, one reader, 2-30 players. 970+ cards written for Australia, for summer, the footy, uni, bucks and hens and kick-ons.',
  og='One reader, 970+ Aussie cards and a pack for every season. For iPhone and Android.',
  nav=[('#how', 'How it works'), ('#packs', 'Packs'), ('#faq', 'FAQ')], download='Download',
  lead="One reader holds the phone. Everyone else looks at each other, not at a screen. One game for the whole year: Aussie packs for summer, the footy, uni, the bucks or hens and kick-ons in someone's backyard. The pack that fits right now is always first.",
  soonTo='Coming soon to', note='For adults 18+. Alcohol-free mode is always included.',
  howK='How it works', howH='Ready in 20 seconds',
  steps=NEW_T['ie']['steps'],
  featK='More than just cards', featH='Things only a phone can do',
  feats=[('Written for Australia', 'Swooping magpies, share house fridges, Origin nights and the Nutbush. Aussie cards, not British ones with a kangaroo on top.')] + NEW_T['ie']['feats'][1:],
  packsK='Packs', packsH='One for every occasion, all year round',
  packsLead='From the long weekend to grand final day. Every pack below has its own Aussie cards, written for Aussie crews, and the pack that fits the season is always first. Try 5 cards from any pack for free before you buy.',
  packs=[('original', 'cover_original.jpg', 'Original', '50 free cards every night', None),
         ('sommer', 'cover_sommer_au.jpg', 'Summer', 'The beach, the barbie and the long weekend', None),
         ('fotball', 'cover_fotball_au.jpg', 'Footy', 'AFL, NRL, Origin, the cricket and the Matildas', None),
         ('student', 'cover_student_au.jpg', 'Uni', 'O-Week, share houses and HECS debt', None),
         ('utdrikning', 'cover_utdrikning_au.jpg', 'Bucks & Hens', 'For the one getting married, and the party bus', None),
         ('nach', 'cover_nach_au.jpg', 'Kick-ons', "Someone's got a backyard and nobody's going home", None)],
  specialsK='', specialsH='', specials=[], soon='Coming soon',
  prices=NEW_T['ie']['prices'],
  respK='Play smart', respH='Made for a good night', resp=NEW_T['ie']['resp'],
  faqK='Questions', faqH='FAQ',
  faq=[(q, a) if q != 'How do I get the Irish cards?' else ('How do I get the Aussie cards?', 'Pick Australia on the start screen. Phones set to English (Australia) start there by themselves.') for q, a in NEW_T['ie']['faq']],
  help='Help', privacy='Privacy', contact='Contact', foot='Adults 18+',
  terms='Terms of use', cookies='Cookies', buy='Purchases & refunds', skip='Skip to content', orgno='Org. no.', country='Norway',
  u=_u(h1=('The party game that ', 'runs the night', ''),
       stats=[('970+', 'Aussie cards'), ('6', 'packs for every season'), ('2-30', 'players'), ('Free', 'to get started')],
       shots=['Team play', 'Twists', 'Rapid', 'Odds', 'Big text'], groups=['Out now', 'Coming soon', 'Only in Australia'], cards='cards', freeCards='50 free cards every night',
       priceK='Buying', priceH=('Pay once. ', 'No subscription.')),
)

# Island: ingen alkohol i teksten utover «án áfengis» (all alkoholreklame er forbudt på Island)
NEW_T['is'] = dict(
  path='/is/', lang='is', title='Partíleikur fyrir fullorðna í símann, 2-30 leikmenn - Get Busted',
  desc='Partíleikur fyrir 18 ára og eldri: einn sími, einn lesari og 2-30 leikmenn. Yfir 480 íslensk spil fyrir partíið, jólin, áramótin og útihátíðina.',
  og='Einn lesari, yfir 480 íslensk spil og sérpakki fyrir útihátíðina. Fyrir iPhone og Android.',
  nav=[('#how', 'Svona virkar það'), ('#packs', 'Pakkar'), ('#faq', 'Spurningar')], download='Sækja',
  lead='Einn heldur á símanum og les upphátt. Hin horfa hvert á annað, ekki á skjá. Íslensk spil fyrir venjuleg kvöld, jólin, áramótin og verslunarmannahelgina. Pakkinn sem passar best við árstímann er alltaf fremstur.',
  soonTo='Væntanlegt í', note='Fyrir 18 ára og eldri. Það er alltaf hægt að spila án áfengis.',
  howK='Svona virkar það', howH='Til í slaginn á 20 sekúndum',
  steps=[('Skráið hópinn', '2 til 30 leikmenn. Nöfnin fara beint á spilin, svo enginn kemst undan.'),
         ('Veljið pakka og styrk', 'Milt, Djarft eða Get Fu**ed. Þið getið valið eitt stig eða fleiri. Spilið hvert fyrir sig, í pörum eða Rauðir á móti Bláum.'),
         ('Lesið upphátt og spilið', 'Lesarinn les spilin. Teningurinn, vendingarnar og Rapid-umferðirnar koma af sjálfu sér.')],
  featK='Meira en bara spil', featH='Það sem aðeins sími getur',
  feats=[('Skrifað fyrir Ísland', 'Þetta reddast, Íslendingabók, heiti potturinn og pylsa klukkan fimm um nótt. Íslensk spil, ekki þýðing.'),
         ('Óvæntar vendingar', 'Sum spil snúast við þegar búið er að lesa þau. Það sem virtist öruggt er það ekki.'),
         ('Rapid', 'Fimm fingur upp og hver fullyrðingin á eftir annarri. Sá sem er fyrstur úr leik tapar.'),
         ('Leyniverkefni', 'Síminn fer til eins leikmanns sem fær verkefni sem enginn annar veit af.'),
         ('Liðaleikur', 'Föst pör eða Rauðir á móti Bláum. Appið heldur utan um stigin.'),
         ('Líkur', '„Hverjar eru líkurnar á að þú ...?“ Þið teljið niður og segið tölu á sama tíma.'),
         ('Stórt letur', 'Stærri stafir sem auðvelt er að lesa upphátt, líka í rökkri. Skiptið með Aa í miðjum leik.'),
         ('Kvöldið í tölum', 'Eftir leikinn: hver var oftast busted, fjöldi spila og Rapid-umferða. Tilbúið til að deila.')],
  packsK='Pakkar', packsH='Fyrir venjuleg kvöld og stóru helgarnar',
  packsLead='Allir pakkarnir eru skrifaðir fyrir íslenska vinahópa. Prófið 5 spil úr hvaða pakka sem er áður en þið kaupið.',
  packs=[('original', 'cover_original.jpg', 'Original', '50 ókeypis spil á hverju kvöldi', None),
         ('jul', 'cover_jul_is.jpg', 'Jól og áramót', 'Jólahlaðborð, skata, skaup og flugeldar', None)],
  specialsK='', specialsH='',
  specials=[('utihatid', 'cover_utihatid.jpg', 'Útihátíð', 'Tjaldið, brekkan og verslunarmannahelgin', None)],
  soon='Væntanlegt',
  prices=[('Ókeypis', '50 spil úr Original á hverju kvöldi. Engin skráning.'),
          ('Einn pakki', 'Þemapakki eða Get Fu**ed-stigið í öllum pökkum. Borgað einu sinni.'),
          ('Kvöldpakki', 'Einn pakki að eigin vali og Get Fu**ed-stigið, ódýrara en hvort í sínu lagi.'),
          ('Busted+', 'Allt appið: allir pakkar, líka þeir sem koma seinna, Get Fu**ed-stigið og Original án takmarkana. Borgað einu sinni, engin áskrift.')],
  respK='Spilið skynsamlega', respH='Gert fyrir gott kvöld',
  resp=[('Án áfengis', 'Sami leikur með stigum. Þá geta allir verið með.'), ('Pásur', 'Vatnspásur og andrými koma inn á milli.'),
        ('Sleppa', 'Það má alltaf sleppa spili. Alltaf.'), ('18+', 'Gert fyrir fullorðna. Hópurinn velur styrkinn.')],
  faqK='Spurningar', faqH='Algengar spurningar',
  faq=[('Er þetta ókeypis?', 'Já. Þú færð 50 spil úr Original ókeypis á hverju kvöldi. Þemapakkar eru keyptir einu sinni og Busted+ opnar allt appið með einni greiðslu. Engin áskrift.'),
       ('Geta allir verið með?', 'Já, allir sem eru 18 ára eða eldri. Í leik án áfengis verður allt að stigum og það má alltaf sleppa spili.'),
       ('Hvað geta margir spilað?', '2 til 30. Stórir hópar fá fleiri spil sem gilda fyrir alla í einu.'),
       ('Hvernig fæ ég íslensku spilin?', 'Veldu Ísland á upphafsskjánum. Símar sem eru stilltir á íslensku byrja þar sjálfkrafa.'),
       ('Er hægt að spila í liðum?', 'Já. Veljið pör eða tvö lið, Rauða á móti Bláum, þegar þið byrjið leikinn. Appið telur stigin.'),
       ('Hvar fæ ég appið?', 'Leitaðu að „Get Busted“ í App Store (iPhone) eða Google Play (Android), eða ýttu á hnappinn efst á síðunni.')],
  help='Hjálp', privacy='Persónuvernd', contact='Hafa samband', foot='18 ára og eldri',
  terms='Skilmálar', cookies='Vafrakökur', buy='Kaup og endurgreiðslur', skip='Beint í efnið', orgno='Skrán. nr.', country='Noregur',
  u=_u(h1=('Partíleikurinn sem ', 'heldur uppi', ' kvöldinu'),
       stats=[('480+', 'íslensk spil'), ('3', 'íslenskir pakkar'), ('2-30', 'leikmenn'), ('18+', 'fyrir fullorðna')],
       shots=['Liðaleikur', 'Óvæntar vendingar', 'Rapid', 'Líkur', 'Stórt letur'], groups=['Komið út', 'Væntanlegt', 'Bara á Íslandi'], cards='spil', freeCards='50 ókeypis spil á hverju kvöldi',
       priceK='Kaup', priceH=('Borgað einu sinni. ', 'Engin áskrift.')),
)

# Butikkmerker: ('ios'|'play', live?) Live = lenke via season.js (STORE). Ikke live = «snart»-tekst og ingen lenke.
STORES = {'fi': (True, True), 'fs': (True, True), 'de': (True, True), 'ie': (True, True), 'au': (True, True), 'is': (True, True)}  # (App Store, Google Play). 21. des: Play åpnet i FI og IE. DE åpnet i Play samme dag (171 land).
STORE_URL = {'ios': 'https://apps.apple.com/app/id6822369497', 'play': 'https://play.google.com/store/apps/details?id=no.getbusted.app'}
DL_ON = {'is': 'Sækja í', 'fi': 'Lataa', 'fs': 'Hämta i', 'de': 'Laden im', 'ie': 'Download on', 'au': 'Download on'}

# Bryteren Suomi / Svenska øverst på den finske siden
FI_SWITCH = {'fi': ('Suomi', 'Svenska'), 'fs': ('Suomi', 'Svenska')}

IMPRESSUM_HTML = """<p>Angaben gemäß § 5 DDG</p>
  <p>Snikkerbua Holding AS<br>Voldgata 27<br>2000 Lillestrøm<br>Norwegen</p>
  <p>Vertreten durch: Emil Saglien Ruud (Geschäftsführer / daglig leder)</p>
  <h2>Kontakt</h2>
  <p>E-Mail: <a href="mailto:kontakt@getbusted.no">kontakt@getbusted.no</a></p>
  <h2>Registereintrag</h2>
  <p>Eingetragen im Unternehmensregister Norwegens (Foretaksregisteret, Brønnøysundregistrene)<br>Organisationsnummer: 927 118 300</p>
  <h2>Verantwortlich für den Inhalt (§ 18 Abs. 2 MStV)</h2>
  <p>Emil Saglien Ruud, Anschrift wie oben</p>
  <h2>Verbraucherstreitbeilegung</h2>
  <p>Wir sind nicht verpflichtet und nicht bereit, an Streitbeilegungsverfahren vor einer Verbraucherschlichtungsstelle teilzunehmen.</p>
  <p>Get Busted ist ein Spiel für Erwachsene ab 18 Jahren.</p>"""

# ---------- Landvalg som i appen (knapp med flagg + land, åpner «Velg land» med flagg, land og språk) ----------
# Flagg som SVG (flagg-emoji vises ikke på Windows)
def _cross(bg, cross, w=22, h=16, x=8, border=None):
    b = f"<path d='M{x},0 V{h} M0,{h/2} H{w}' stroke='{border}' stroke-width='4'/>" if border else ''
    return f"<svg viewBox='0 0 {w} {h}' aria-hidden='true'><rect width='{w}' height='{h}' fill='{bg}'/>{b}<path d='M{x},0 V{h} M0,{h/2} H{w}' stroke='{cross}' stroke-width='2'/></svg>"
FLAGS = {
 'no': _cross('#BA0C2F', '#00205B', border='#fff'),
 'sv': _cross('#006AA7', '#FECC00', 16, 10, 5).replace("stroke-width='2'", "stroke-width='2'"),
 'da': _cross('#C8102E', '#fff', 37, 28, 14).replace("stroke-width='2'", "stroke-width='4'"),
 'fi': _cross('#fff', '#002F6C', 18, 11, 6.5).replace("stroke-width='2'", "stroke-width='3'"),
 'en': "<svg viewBox='0 0 60 36' aria-hidden='true'><rect width='60' height='36' fill='#012169'/><path d='M0,0 60,36 M60,0 0,36' stroke='#fff' stroke-width='7'/><path d='M0,0 60,36 M60,0 0,36' stroke='#C8102E' stroke-width='3'/><path d='M30,0 V36 M0,18 H60' stroke='#fff' stroke-width='11'/><path d='M30,0 V36 M0,18 H60' stroke='#C8102E' stroke-width='6'/></svg>",
 'ie': FLAG_IE.replace(" width='22' height='13'", ''),
 'au': FLAG_AU.replace(" width='22' height='13'", ''),
 'is': FLAG_IS.replace(" width='22' height='13'", ''),
 'de': FLAG_DE.replace(" width='22' height='13'", ''),
}
# Landnavn på sidens språk (som country.names i appen)
_N_EN = {'no': 'Norway', 'sv': 'Sweden', 'da': 'Denmark', 'en': 'United Kingdom', 'ie': 'Ireland', 'fi': 'Finland', 'de': 'Germany', 'au': 'Australia', 'is': 'Iceland'}
_N_SV = {'no': 'Norge', 'sv': 'Sverige', 'da': 'Danmark', 'en': 'Storbritannien', 'ie': 'Irland', 'fi': 'Finland', 'de': 'Tyskland', 'au': 'Australien', 'is': 'Island'}
COUNTRY_NAMES = {
 'is': {'no': 'Noregur', 'sv': 'Svíþjóð', 'da': 'Danmörk', 'en': 'Bretland', 'ie': 'Írland', 'fi': 'Finnland', 'de': 'Þýskaland', 'au': 'Ástralía', 'is': 'Ísland'},
 'en': _N_EN, 'ie': _N_EN, 'au': _N_EN, 'sv': _N_SV, 'fs': _N_SV,
 'da': {'no': 'Norge', 'sv': 'Sverige', 'da': 'Danmark', 'en': 'Storbritannien', 'ie': 'Irland', 'fi': 'Finland', 'de': 'Tyskland', 'au': 'Australien', 'is': 'Island'},
 'fi': {'no': 'Norja', 'sv': 'Ruotsi', 'da': 'Tanska', 'en': 'Iso-Britannia', 'ie': 'Irlanti', 'fi': 'Suomi', 'de': 'Saksa', 'au': 'Australia', 'is': 'Islanti'},
 'de': {'no': 'Norwegen', 'sv': 'Schweden', 'da': 'Dänemark', 'en': 'Großbritannien', 'ie': 'Irland', 'fi': 'Finnland', 'de': 'Deutschland', 'au': 'Australien', 'is': 'Island'},
}
LANG_LABEL = {'is': 'Íslenska', 'no': 'Norsk', 'sv': 'Svenska', 'da': 'Dansk', 'en': 'English', 'ie': 'English', 'fi': 'Suomi · Svenska', 'de': 'Deutsch', 'au': 'English'}
_PT = {'is': ('Veldu land', 'Loka', 'Missing your country?', 'Suggest a country'),
       'en': ('Choose country', 'Close', 'Missing your country?', 'Suggest a country'),
       'sv': ('Välj land', 'Stäng', 'Missing your country?', 'Suggest a country'),
       'da': ('Vælg land', 'Luk', 'Missing your country?', 'Suggest a country'),
       'fi': ('Valitse maa', 'Sulje', 'Missing your country?', 'Suggest a country'),
       'de': ('Land wählen', 'Schließen', 'Missing your country?', 'Suggest a country')}
PICK_T = {**_PT, 'ie': _PT['en'], 'au': _PT['en'], 'fs': _PT['sv']}
# Land som ikke er åpnet i butikkene ennå: får «Kommer snart» i landvalget. Fjern landet herfra når appen med språket er godkjent og ute.
COUNTRY_SOON = {'au', 'is'}  # 31. des: kommer med 1.0.6. Tøm settet når 1.0.6 er ute i begge butikker, og kjør build.py: da får sidene butikklenker, vanlige tekster og videresending igjen.
SOON_LABEL = {'is': 'Væntanlegt', 'en': 'Coming soon', 'ie': 'Coming soon', 'au': 'Coming soon', 'sv': 'Kommer snart', 'fs': 'Kommer snart', 'da': 'Kommer snart', 'fi': 'Tulossa pian', 'de': 'Bald verfügbar'}

# Tekster mens landet står som «Kommer snart». Alt her slås av av seg selv når landet tas ut av COUNTRY_SOON.
SOON_T = {
  'au': dict(download='Coming soon', soonTo='Coming soon', group='In from day one',
             desc='Coming soon to Australia: a party game app for adults 18+. One phone, one reader, 2-30 players. 970+ Aussie cards for summer, the footy, uni, bucks and hens and kick-ons.',
             og='Coming soon to iPhone and Android: one reader, 970+ Aussie cards and a pack for every season.',
             faq={'How do I get the Aussie cards?': ('How do I get the Aussie cards?', 'They arrive with the next update of the app. Then you pick Australia on the start screen, and phones set to English (Australia) start there by themselves.'),
                  'Where do I get it?': ('When is it out?', 'Soon, on iPhone and Android. The Aussie cards are ready and arrive with the next update in the App Store and on Google Play.')}),
  'is': dict(download='Væntanlegt', group='Með frá byrjun',
             desc='Væntanlegt á Íslandi: partíleikur fyrir 18 ára og eldri. Einn sími, einn lesari og 2-30 leikmenn. Yfir 480 íslensk spil fyrir partíið, jólin, áramótin og útihátíðina.',
             og='Væntanlegt fyrir iPhone og Android: einn lesari, yfir 480 íslensk spil og sérpakki fyrir útihátíðina.',
             faq={'Hvernig fæ ég íslensku spilin?': ('Hvernig fæ ég íslensku spilin?', 'Þau koma með næstu uppfærslu á appinu. Þá velur þú Ísland á upphafsskjánum og símar sem eru stilltir á íslensku byrja þar sjálfkrafa.'),
                  'Hvar fæ ég appið?': ('Hvenær kemur þetta út?', 'Bráðum, bæði fyrir iPhone og Android. Íslensku spilin eru tilbúin og koma með næstu uppfærslu í App Store og Google Play.')}),
}
for _l in COUNTRY_SOON & set(SOON_T):
    _s, _t = SOON_T[_l], NEW_T[_l]
    assert set(_s['faq']) <= {q for q, _ in _t['faq']}, _l
    _t.update(download=_s['download'], soonTo=_s.get('soonTo', _t['soonTo']), desc=_s['desc'], og=_s['og'], faq=[_s['faq'].get(q, (q, a)) for q, a in _t['faq']])
    _t['u']['groups'] = [_s['group']] + list(_t['u']['groups'][1:])
    STORES[_l] = (False, False)
