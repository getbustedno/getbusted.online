"""«Jeg har aldri»-side per land: regler og 32 påstander. Påstandene er plukket fra appens nivå 1-kort og skrevet om til jeg-form.
Regler: ingen drikke, ingen sex, ingen priser, ingen navn. groups: (overskrift, [påstander]). Hver påstand fullfører «start»."""

ALDRI_PATH = {
    'en': '/never-have-i-ever/', 'sv': '/se/jag-har-aldrig/', 'da': '/dk/jeg-har-aldrig/',
    'fi': '/fi/en-ole-koskaan/', 'fs': '/fi/sv/jag-har-aldrig/', 'de': '/de/ich-hab-noch-nie/',
    'ie': '/ie/never-have-i-ever/', 'no': 'https://getbusted.no/jeg-har-aldri/',
}

ALDRI = {
 'sv': dict(menu='Jag har aldrig', kicker='32 påståenden', title='Jag har aldrig: 32 frågor för vuxna - Get Busted',
  desc='32 ”jag har aldrig”-frågor för vuxna, från tvättstugan till Finlandsbåten. Regler, tips och påståenden som ni kan läsa upp direkt.',
  h1=('Jag har ', 'aldrig'), lead='En person läser ett påstående. Alla som har gjort det får ett poäng och måste erkänna. Här är 32 påståenden skrivna för svenska kompisgäng, redo att läsas högt.',
  rulesH='Så spelar ni', rules=['Sätt er i ring och välj en läsare.', 'Läs påståendet högt: ”Jag har aldrig ...”', 'Alla som har gjort det räcker upp handen och får ett poäng.', 'Gänget får ställa en följdfråga. Den med flest poäng på slutet är kvällens mest busted.'],
  listK='Påståendena', listH='Jag har aldrig ...',
  groups=[('Vardagen', ['satt upp en passivt aggressiv lapp i tvättstugan', 'stått i bostadskön längre än mitt längsta förhållande', 'gömt mig bakom en hylla på ICA för att slippa prata med någon', 'swishat fel person och fått tigga tillbaka pengarna', 'låtit bli att swisha och hoppats att det skulle glömmas bort', 'sagt ”jag bor i Stockholm” fast jag bor i Märsta', 'bråkat så högt på IKEA att personalen kom', 'lagt upp en story klockan tre och raderat den klockan elva']),
          ('På resan', ['glömt passet hemma och märkt det först på Arlanda', 'klappat när planet landade på Gran Canaria', 'släpat hem minst tre kilo lösgodis från Finlandsbåten', 'pratat om flygskam och sedan flugit till Thailand samma år', 'haft tre tröjor och en jacka genom säkerhetskontrollen på Skavsta', 'lagt upp en bild på flygplansvingen från ett plan som bara skulle till Umeå', 'betalat mer för handbagaget än för själva biljetten', 'blivit bestulen på något av en apa']),
          ('Jul och familj', ['förlorat Whamageddon innan december var halvvägs', 'lagt ut en julklapp på Blocket innan nyår', 'ljugit om att SJ ställde in tåget för att slippa åka hem till jul', 'köpt alla julklappar på en mack på julaftons morgon', 'haft kvar julgranen till februari', 'svarat mormor med en tumme upp när hon swishade julpengar', 'ätit mer pepparkaksdeg än det blev kakor', 'snott det bästa paketet i julklappsleken från min yngsta kusin']),
          ('Sport och tv', ['gråtit mer efter ett derby än efter ett uppbrott', 'tippat emot mitt eget lag på Stryktipset', 'sjukanmält mig till korpmatchen för att det regnade', 'slängt en handkontroll i väggen efter en förlust i FIFA', 'gått hem i halvtid och sedan sagt att jag såg hela matchen', 'missat det enda målet för att jag stod i korvkön', 'gråtit till ICA:s julreklam', 'somnat i soffan före tolvslaget'])],
  tipsH='Så blir det bättre', tips=['Börja lugnt och ta de vassare när alla är igång.', 'Hitta på egna påståenden om något ni vet att någon i rummet har gjort.', 'Alla får stå över.'],
  appH=('Fler påståenden i ', 'appen'), appLead='Get Busted har över 2 900 svenska kort. Appen blandar påståenden med pekleken, sanningar och hemliga uppdrag, och sätter in era namn.',
  faq=[('Hur många måste vi vara?', 'Fyra eller fler är bäst, men det går från två. I stora gäng går det snabbt, eftersom alla svarar samtidigt.'), ('Vad är bra ”jag har aldrig”-frågor?', 'De som är konkreta och lite pinsamma, men inte sårande. ”Jag har aldrig ljugit” träffar alla. ”Jag har aldrig satt upp en lapp i tvättstugan” ger en historia.'), ('Kan man spela utan alkohol?', 'Ja, den här varianten spelas med poäng.')]),

 'fs': dict(menu='Jag har aldrig', kicker='32 påståenden', title='Jag har aldrig: 32 frågor för gäng i Finland - Get Busted',
  desc='32 ”jag har aldrig”-frågor på finlandssvenska: stugan, Sverigebåten, hockeyn och livet på två språk. Regler och påståenden att läsa upp direkt.',
  h1=('Jag har ', 'aldrig'), lead='Någon läser ett påstående. Alla som har gjort det får ett poäng och måste berätta. De här 32 är skrivna för gäng i Finland, och de flesta går att skrika ut på två språk.',
  rulesH='Så spelar ni', rules=['Sätt er i ring och välj en läsare.', 'Läs påståendet högt: ”Jag har aldrig ...”', 'Alla som har gjort det räcker upp handen och får ett poäng.', 'Gänget får ställa en följdfråga, på valfritt språk.'],
  listK='Påståendena', listH='Jag har aldrig ...',
  groups=[('Livet på två språk', ['börjat på svenska i butiken och fått ”puhu vaan suomea” tillbaka', 'fått frågan om jag är rik bara för att jag är finlandssvensk', 'svarat ”joo joo” på finska utan att förstå ett ord', 'glömt att det var Svenska dagen', 'sagt ”Schweiz” till en finskspråkig och fått förklara vad jag menar', 'sagt till en utlänning att finländare aldrig pratar, och sedan pratat en timme i sträck', 'översatt en finsk svordom för en rikssvensk', 'sett en hel säsong av Salatut elämät på en helg och förnekat det']),
          ('Vardagen', ['väntat i trappan tills hissen gått för att slippa prata med grannen', 'suttit ytterst på bussen så att ingen ska sätta sig bredvid', 'gått till Lidl för en enda sak och kommit ut med två kassar', 'bjudit en utlänning på salmiak bara för att se minen', 'ätit en hel påse salmiak på en kväll', 'sagt ”nu måste jag gå” och stått i tamburen en halvtimme till', 'låtsats prata i telefon för att slippa hälsa på en bekant', 'röstat oftare i Putous än i valet']),
          ('Stugan och båten', ['tappat mobilen i sjön vid stugan', 'hoppat i en vak bara för att någon sa att jag inte vågar', 'åkt Sverigebåten till Stockholm utan att gå i land', 'sjungit karaoke på Sverigebåten så att en främling filmade', 'sovit hela flyget till Kanarieöarna och vaknat när alla klappade', 'köpt biljett till Ruisrock och sett en enda spelning', 'vaknat i en främmande stuga utan att veta vilken kommun jag är i', 'pratat om vädret i varje samtal en hel vecka']),
          ('Hockey och jul', ['tappat rösten under en VM-final', 'haft samma strumpor hela VM för att Finland vann första matchen', 'förklarat offside fel för någon som hade rätt', 'skrikit på domaren på tv så att grannen bankade i väggen', 'köpt alla julklappar på ABC på julafton', 'känt igen tomten som pappa på klockan', 'gett bort samma julklapp som jag själv fick förra året', 'ätit skinka till frukost fem dagar i rad'])],
  tipsH='Så blir det bättre', tips=['Låt varje spelare läsa på sitt eget språk.', 'Hitta på egna påståenden om något ni vet att någon i rummet har gjort.', 'Alla får stå över.'],
  appH=('Fler påståenden i ', 'appen'), appLead='Get Busted har över 1 400 kort för Finland, alla på både finlandssvenska och finska. Appen blandar påståenden med pekleken, sanningar och hemliga uppdrag, och sätter in era namn.',
  faq=[('Hur många måste vi vara?', 'Fyra eller fler är bäst, men det går från två. Alla svarar samtidigt, så det funkar också med ett stort gäng.'), ('Vad heter leken på finska?', 'En ole koskaan. Reglerna är desamma, så ni kan blanda språken fritt.'), ('Kan man spela utan alkohol?', 'Ja, den här varianten spelas med poäng.')]),

 'da': dict(menu='Jeg har aldrig', kicker='32 udsagn', title='Jeg har aldrig: 32 spørgsmål til voksne - Get Busted',
  desc='32 ”jeg har aldrig”-spørgsmål til voksne, fra cykelstien til sommerhuset. Regler, tips og udsagn, I kan læse højt med det samme.',
  h1=('Jeg har ', 'aldrig'), lead='Én læser et udsagn op. Alle, der har gjort det, får et point og skal indrømme det. Her er 32 udsagn skrevet til danske vennegrupper, klar til at blive læst højt.',
  rulesH='Sådan spiller I', rules=['Sæt jer i en rundkreds, og vælg en oplæser.', 'Læs udsagnet højt: ”Jeg har aldrig ...”', 'Alle, der har gjort det, rækker hånden op og får et point.', 'Gruppen må stille ét opfølgende spørgsmål. Flest point til sidst er aftenens mest busted.'],
  listK='Udsagnene', listH='Jeg har aldrig ...',
  groups=[('Hverdagen', ['råbt ad en turist, der gik midt på cykelstien', 'glemt at checke ud med Rejsekortet', 'brugt ”DSB er forsinket” som undskyldning uden at have taget toget', 'sendt en MobilePay-anmodning på 12 kroner', 'sukket højt i Netto-køen, indtil de åbnede en kasse mere', 'fået en bøde for at cykle uden lys', 'ladet, som om jeg ikke taler dansk, for at slippe for en hverver på Strøget', 'skrevet en vred mail til DSB']),
          ('Venner og gruppechat', ['meldt afbud med ”jeg har feber” og så været med i en andens story', 'skrevet ”vi må snart ses!” til en, jeg har undgået i to år', 'solgt noget på Vinted, som jeg har fået i gave', 'sagt ”det var hyggeligt” om en aften, der var forfærdelig', 'MobilePayet den forkerte og været for flov til at bede om pengene', 'lavet en DBA-handel og opdaget, at jeg kendte sælgeren fra Tinder', 'spurgt, om nogen ville have noget fra 7-Eleven, og kun købt til mig selv', 'talt grimt om nogen på dansk i udlandet og opdaget, at de var danske']),
          ('Sommerhuset', ['været i Vesterhavet i fire sekunder og kaldt det en dukkert', 'smidt min taske på dobbeltsengen, før motoren var slukket', 'taget min egen dyne med i sommerhus', 'tjekket DMI’s regnradar oftere end mine beskeder', 'smidt Bezzerwizzer-brættet, fordi nogen tog min kategori', 'kørt ned på stranden på Rømø og siddet fast', 'spist hele posen Haribo, der var købt til fælles', 'ringet til udlejningsbureauet, fordi wifi’en var nede']),
          ('Jul og traditioner', ['tabt Whamageddon, inden december var halvvejs', 'gemt mandlen i kinden, så familien måtte spise videre', 'genbrugt en julegave og glemt at fjerne kortet', 'stjålet sværen fra flæskestegen, før den kom på bordet', 'været hemmelig nisseven og glemt det efter to dage', 'taget en gave i pakkelegen, jeg ikke engang ville have', 'set hele Matador mere end to gange', 'grædt til Melodi Grand Prix'])],
  tipsH='Sådan bliver det bedre', tips=['Start roligt, og tag de skrappere, når alle er varme.', 'Find selv på udsagn om noget, I ved, at én i rummet har gjort.', 'Alle må springe over.'],
  appH=('Flere udsagn i ', 'appen'), appLead='Get Busted har over 3.000 danske kort. Appen blander udsagn med pegelege, sandheder og hemmelige missioner og sætter jeres navne ind.',
  faq=[('Hvor mange skal vi være?', 'Fire eller flere er bedst, men det virker fra to. I store grupper går det hurtigt, fordi alle svarer på én gang.'), ('Hvad er gode ”jeg har aldrig”-spørgsmål?', 'Dem, der er konkrete og lidt pinlige, men ikke sårende. ”Jeg har aldrig løjet” rammer alle. ”Jeg har aldrig råbt ad en turist på cykelstien” giver en historie.'), ('Kan det spilles uden alkohol?', 'Ja, denne udgave spilles med point.')]),

 'en': dict(menu='Never have I ever', kicker='32 statements', title='Never have I ever: 32 questions for adults - Get Busted',
  desc='32 never have I ever questions for adults, from the group chat to the budget flight. Rules, tips and statements you can read out right now.',
  h1=('Never have ', 'I ever'), lead='One person reads a statement. Everyone who has done it takes a point and has to own up. Here are 32 written for British friend groups, ready to read out loud.',
  rulesH='How to play', rules=['Sit in a circle and pick a reader.', 'Read it out: “Never have I ever ...”', 'Everyone who has done it puts a hand up and takes a point.', 'The group gets one follow-up question. Most points at the end is the most busted.'],
  listK='The statements', listH='Never have I ever ...',
  groups=[('Phones and group chats', ['called in sick and then shown up on someone’s story that night', 'sent a friend a payment request for £1.80', 'muted the family WhatsApp and missed something important', 'asked ChatGPT if my text was “too much” before sending it', 'hidden my Spotify Wrapped because of one artist', 'hit reply all on an email meant for one person', 'sent a voice note longer than five minutes', 'been in a holiday group chat that never booked a single flight']),
          ('Everyday shame', ['said “you too” to a waiter who told me to enjoy my meal', 'told a friend’s story as if it were my own', 'talked about a film I’ve never seen', 'answered to the wrong name at a coffee shop for so long it’s too late to correct them', 'worn something with the tags tucked in so I could send it back', 'told a delivery rider “I’ll take it through to the others” when there were no others', 'paused my Strava so nobody would see me walking', 'moved my mouse every few minutes to keep my status green']),
          ('Holidays', ['worn three jumpers and a coat onto a plane to dodge the bag fee', 'cleaned an entire Airbnb that charged me a cleaning fee', 'heard my own name in a final boarding call', 'stood up the second the seatbelt sign went off, then waited 15 minutes in the aisle', 'fallen asleep on a sunbed and woken up with a phone-shaped tan line', 'posted a “Euro summer” photo dump from a trip where it rained', 'followed the sat nav down a road that was clearly a field', 'owed someone money from a trip for more than a year']),
          ('Christmas and football', ['cried at the John Lewis advert', 'lost Whamageddon on the first of December', 'regifted a Secret Santa present at the next Secret Santa', 'had a Monopoly fight that ended with someone leaving the room', 'travelled four hours to watch a 0-0', 'owned a shirt with the name of a player who has since left', 'queued for a pie at half-time and missed both goals', 'checked the score under the table at dinner'])],
  tipsH='How to make it better', tips=['Start gentle and save the bold ones for later.', 'Make up statements about something you know one person in the room has done.', 'Anyone can pass.'],
  appH=('More in ', 'the app'), appLead='Get Busted has over 2,500 cards in English. The app mixes statements with pointing, truths and secret missions, and puts your names on the cards.',
  faq=[('How many people do you need?', 'Four or more is best, but it works with two. Everyone answers at once, so big groups move quickly.'), ('What makes a good never have I ever question?', 'Be specific and a little embarrassing, never hurtful. “Never have I ever lied” gets everyone. “Never have I ever cleaned an Airbnb that charged me a cleaning fee” gets a story.'), ('Can you play without drinking?', 'Yes. This version is played for points.')]),

 'ie': dict(menu='Never have I ever', kicker='32 Irish statements', title='Never have I ever, Irish edition: 32 questions - Get Busted',
  desc='32 never have I ever questions written for Ireland: the Mammy, the county jersey, the afters and Christmas Eve at home. Rules and statements to read out.',
  h1=('Never have I ever, ', 'Irish edition'), lead='Read one out. Everyone who has done it takes a point and tells the story. These 32 only work in a room where somebody owns a county jersey.',
  rulesH='How to play', rules=['Get everyone into the kitchen and pick a reader.', 'Read it out: “Never have I ever ...”', 'Hands up if you have. That’s a point.', 'The room gets one follow-up question, and “ah, it’s a long story” is not an answer.'],
  listK='The statements', listH='Never have I ever ...',
  groups=[('The usual', ['said “I’m grand” while very clearly not grand', 'left a party without telling a single person', 'called someone “your man” because I’d forgotten his name', 'had a chicken fillet roll for breakfast, lunch and dinner on the same day', 'told my Mammy I was “staying in a friend’s” when I was not', 'had a spice bag at 3am and regretted nothing', 'walked home from town in shoes that were never made for walking', 'left my coat behind and walked home in the rain without it']),
          ('The afters', ['said “I’ll just go for an hour”', 'watched someone take out a guitar at 5am and known it was over', 'made toast for twelve people at 5am', 'been introduced to the same person four times in one night', 'walked home in daylight past people going to Mass', 'stolen a hoodie from someone’s house and still have it', 'fought for control of the speaker', 'been told to keep it down by a neighbour in a dressing gown']),
          ('The match', ['worn my county jersey to a wedding, a funeral or a job interview', 'watched a hurling match and pretended I could see the ball the whole time', 'told a foreigner that hurling is “like hockey” and regretted it', 'been told what Italia 90 was like more than ten times', 'given out about the club lotto and still bought a line', 'shouted at the ref on The Sunday Game from my own couch', 'sold raffle tickets for the club to people who didn’t want them', 'said “there’s always next year” more times than I can count']),
          ('Christmas at home', ['cried at the Late Late Toy Show', 'been given out to before I got my coat off', 'robbed all the good ones out of the Roses tin', 'been made to sit in the good room in a stiff jumper', 'gone to Midnight Mass mostly to see who’d come home', 'done a Christmas Day swim and screamed the whole way in', 'cried at Dublin Airport arrivals watching other people’s families', 'eaten turkey sandwiches for five days straight'])],
  tipsH='How to make it better', tips=['Start with the usual and work up to the afters.', 'Make one up about something you know somebody in the room did.', 'Anyone can pass, even your cousin.'],
  appH=('More in ', 'the app'), appLead='Get Busted has over 1,200 cards written for Ireland. Pick Ireland on the start screen, and the app mixes statements with pointing, truths and secret missions, with your names on the cards.',
  faq=[('How many people do you need?', 'Four or more is best. Everyone answers at once, so it works for a full kitchen too.'), ('Is it good for a hen or a stag?', 'Yes. It is the quickest way to find out what the other group of friends knows about the bride or groom.'), ('Can you play without drinking?', 'Yes. This version is played for points.')]),

 'fi': dict(menu='En ole koskaan', kicker='32 väitettä', title='En ole koskaan: 32 kysymystä aikuisille - Get Busted',
  desc='32 ”en ole koskaan” -kysymystä aikuisille: mökki, Ruotsinlaiva, lätkä ja joulu. Säännöt, vinkit ja väitteet, jotka voi lukea ääneen heti.',
  h1=('En ole ', 'koskaan'), lead='Yksi lukee väitteen. Jokainen, joka on tehnyt sen, saa pisteen ja joutuu tunnustamaan. Nämä 32 väitettä on kirjoitettu suomalaiselle porukalle.',
  rulesH='Näin pelaatte', rules=['Istukaa rinkiin ja valitkaa lukija.', 'Lukekaa väite ääneen: ”En ole koskaan ...”', 'Jokainen, joka on tehnyt sen, nostaa käden ja saa pisteen.', 'Muut saavat kysyä yhden jatkokysymyksen. Eniten pisteitä kerännyt on illan häviäjä.'],
  listK='Väitteet', listH='En ole koskaan ...',
  groups=[('Arki', ['odottanut rappukäytävässä, että hissi lähtee, ettei tarvitse jutella naapurin kanssa', 'istunut bussissa käytäväpaikalla, jotta kukaan ei istuisi viereeni', 'sanonut kassalle ”kiitos, samoin” väärässä kohdassa', 'mennyt Lidliin ostamaan yhtä asiaa ja tullut ulos kahden kassin kanssa', 'sanonut ”pitää lähteä” ja seissyt eteisessä vielä puoli tuntia', 'esittänyt puhuvani puhelimeen, ettei tarvitse moikata tuttua', 'katsonut koko kautta Salattuja elämiä yhdessä viikonlopussa ja kieltänyt sen', 'äänestänyt Putouksessa useammin kuin vaaleissa']),
          ('Mökki ja laiva', ['pudottanut puhelintani järveen mökillä', 'hypännyt avantoon vain siksi, että joku sanoi, etten uskalla', 'mennyt Ruotsinlaivalla Tukholmaan käymättä kertaakaan maissa', 'laulanut laivan karaokessa niin, että joku tuntematon kuvasi sen', 'nukkunut koko lentoa Kanarialle ja herännyt, kun muut taputtivat', 'ostanut lippua Ruisrockiin ja nähnyt vain yhden keikan', 'antanut ulkomaalaiselle salmiakkia vain nähdäkseni ilmeen', 'kommentoinut säätä jokaisessa keskustelussa koko viikon']),
          ('Lätkä', ['hypännyt suihkulähteeseen MM-kullan jälkeen', 'menettänyt ääntäni MM-finaalin aikana', 'katsonut MM-ottelua salaa töissä', 'pitänyt samoja sukkia koko kisojen ajan, koska Suomi voitti ensimmäisen pelin', 'selittänyt paitsiosääntöä väärin jollekulle, joka oli oikeassa', 'huutanut tuomarille televisiossa niin, että naapuri koputti seinään', 'seurannut Liigaa vasta pudotuspeleistä alkaen', 'matkinut Mertarannan selostusta']),
          ('Joulu ja suku', ['tunnistanut joulupukkia isäkseni kellosta', 'ostanut kaikkia joululahjoja aattona ABC:ltä', 'nukahtanut sohvalle kesken Lumiukon', 'antanut lahjaksi samaa lahjaa, jonka sain itse viime vuonna', 'syönyt pellillistä joulutorttuja yksin', 'heittänyt salaa rosollia roskiin ja kehunut sitä', 'syönyt kinkkua aamiaiseksi viitenä päivänä putkeen', 'vastannut tädille ”ei vielä” viidettä joulua putkeen'])],
  tipsH='Näin pelistä tulee parempi', tips=['Aloittakaa kevyesti ja säästäkää rohkeimmat loppuun.', 'Keksikää väite jostain, minkä tiedätte jonkun huoneessa tehneen.', 'Aina saa jättää väliin.'],
  appH=('Lisää väitteitä ', 'sovelluksessa'), appLead='Get Bustedissa on yli 1 400 korttia Suomeen, kaikki suomeksi ja ruotsiksi. Sovellus sekoittaa väitteet, osoittelun, totuudet ja salaiset tehtävät ja laittaa kortteihin teidän nimenne.',
  faq=[('Montako pelaajaa tarvitaan?', 'Neljä tai enemmän on paras, mutta peli toimii jo kahdella. Kaikki vastaavat yhtä aikaa, joten se sopii isollekin porukalle.'), ('Mikä on hyvä ”en ole koskaan” -kysymys?', 'Tarkka ja vähän nolo, mutta ei loukkaava. ”En ole koskaan valehdellut” osuu kaikkiin. ”En ole koskaan odottanut hissin lähtevän” tuo tarinan.'), ('Voiko pelata ilman alkoholia?', 'Kyllä, tätä versiota pelataan pisteillä.')]),

 'de': dict(menu='Ich hab noch nie', kicker='32 Aussagen', title='Ich hab noch nie: 32 Fragen für Erwachsene - Get Busted',
  desc='32 „Ich hab noch nie“-Fragen für Erwachsene: WG, Bahn, Späti und Kreisliga. Mit Regeln, Tipps und Aussagen, die ihr sofort vorlesen könnt.',
  h1=('Ich hab ', 'noch nie'), lead='Jemand liest eine Aussage vor. Wer es schon gemacht hat, bekommt einen Punkt und muss es zugeben. Hier sind 32 Aussagen, geschrieben für Freundeskreise in Deutschland.',
  rulesH='So spielt ihr', rules=['Setzt euch in den Kreis und bestimmt, wer vorliest.', 'Lest die Aussage laut vor: „Ich hab noch nie ...“', 'Wer es schon gemacht hat, hebt die Hand und bekommt einen Punkt.', 'Die Runde darf eine Nachfrage stellen. Wer am Ende die meisten Punkte hat, ist am meisten busted.'],
  listK='Die Aussagen', listH='Ich hab noch nie ...',
  groups=[('WG und Alltag', ['in der WG-Gruppe passiv-aggressiv über den Abwasch geschrieben', 'am Sonntag vor dem geschlossenen Supermarkt gestanden', 'nachts um drei die Seite vom Bürgeramt neu geladen, um einen Termin zu bekommen', 'so viele Pfandflaschen gesammelt, dass ich sie mit dem Auto wegbringen musste', 'einen Streit über Mülltrennung angefangen', 'an der Aldi-Kasse vor Stress alles wieder fallen gelassen', 'bei Kleinanzeigen eine Stunde um fünf Euro verhandelt', 'eine wütende Google-Bewertung geschrieben']),
          ('Handy und Gruppenchat', ['so getan, als würde ich telefonieren, um mit niemandem reden zu müssen', 'eine Sprachnachricht über drei Minuten verschickt', 'eine Story gepostet und nach fünf Minuten wieder gelöscht', 'nach mehr als einer Woche „Sorry für die späte Antwort“ geschrieben', 'in einer Umfrage zugesagt und bin dann nicht gekommen', 'in den Gruppenchat geschrieben, was nur für eine Person gedacht war', 'meinen Spotify-Jahresrückblick verschwiegen, weil er zu peinlich war', 'den Namen von jemandem vergessen und den ganzen Abend „Digga“ gesagt']),
          ('Unterwegs', ['in der S-Bahn so fest geschlafen, dass mich an der Endstation jemand geweckt hat', 'wegen der Bahn einen Anschluss verpasst', 'im Urlaub um sechs Uhr morgens eine Liege mit dem Handtuch reserviert', 'im Ausland nach deutschem Brot gesucht', 'an der Clubtür gesagt, ich wollte sowieso woanders hin', 'ein Blitzerfoto eigentlich ganz gut gefunden', 'beim Döner „mit alles und scharf“ gesagt und es bereut', 'beim Ausparken Zuschauer bekommen']),
          ('Fußball und Feiertage', ['ein Eigentor geschossen und es als Vorlage verkauft', 'in der Kreisklasse mit dem Schiri gestritten', 'in der Tipprunde den letzten Platz belegt', 'für eine Bratwurst angestanden und beide Tore verpasst', 'an Heiligabend mittags im Schlafanzug „Drei Haselnüsse für Aschenbrödel“ geschaut', 'ein Geschenk am 24. an der Tankstelle gekauft', 'mehr Plätzchenteig gegessen, als am Ende Plätzchen da waren', 'das Dschungelcamp geschaut und es „ironisch“ genannt'])],
  tipsH='So wird es besser', tips=['Fangt harmlos an und hebt euch die mutigen Aussagen für später auf.', 'Denkt euch eine Aussage aus über etwas, das jemand im Raum garantiert gemacht hat.', 'Jeder darf aussetzen.'],
  appH=('Mehr davon in ', 'der App'), appLead='Get Busted hat über 1.400 deutsche Karten. Die App mischt Aussagen mit Zeigerunden, Wahrheiten und geheimen Missionen und setzt eure Namen ein.',
  faq=[('Wie viele Leute braucht man?', 'Am besten vier oder mehr, es geht aber auch zu zweit. Alle antworten gleichzeitig, deshalb klappt es auch in großen Runden.'), ('Was sind gute „Ich hab noch nie“-Fragen?', 'Konkrete und leicht peinliche, aber nie verletzende. „Ich hab noch nie gelogen“ trifft alle. „Ich hab noch nie eine Liege reserviert“ bringt eine Geschichte.'), ('Kann man das ohne Alkohol spielen?', 'Ja, diese Variante wird mit Punkten gespielt.')]),
}


import html, json
E = html.escape

def body(g, badges, note, faqK, faqH, links):
    """Innholdet på siden. getbusted.no/_kilde/aldri.py har samme oppsett med norsk tekst."""
    rules = ''.join(f'<li>{E(x)}</li>' for x in g['rules'])
    tips = ''.join(f'<li>{E(x)}</li>' for x in g['tips'])
    groups = ''.join(f"<div class='feature'><h3>{E(h)}</h3><p class='never-start'>{E(g['listH'])}</p><ul class='never'>" + ''.join(f'<li>{E(x)}</li>' for x in items) + '</ul></div>' for h, items in g['groups'])
    faq = ''.join(f'<details><summary>{E(q)}</summary><p>{E(a)}</p></details>' for q, a in g['faq'])
    return f"""<section class="hero lp">
  <div class="wrap">
    <div>
      <p class="kicker">{E(g['kicker'])}</p>
      <h1>{E(g['h1'][0])}<em>{E(g['h1'][1])}</em></h1>
      <p class="lead">{E(g['lead'])}</p>
    </div>
    <div class="stage lp-stage" aria-hidden="true"><img class="cover" src="/img/cover_original.jpg" alt="" style="--c:#B7D147" width="360" height="503"></div>
  </div>
</section>

<section class="alt">
  <div class="wrap">
    <p class="kicker">{E(g['listK'])}</p>
    <h2>{E(g['listH'])}</h2>
    <div class="features games">{groups}</div>
  </div>
</section>

<section>
  <div class="wrap">
    <h2>{E(g['rulesH'])}</h2>
    <div class="lp-tips"><ol>{rules}</ol></div>
    <div class="lp-tips"><h3>{E(g['tipsH'])}</h3><ul>{tips}</ul></div>
  </div>
</section>

<section class="alt">
  <div class="wrap">
    <h2>{E(g['appH'][0])}<em>{E(g['appH'][1])}</em></h2>
    <p class="lead">{E(g['appLead'])}</p>
    {badges}
    <p class="note">{E(note)}</p>
  </div>
</section>

<section>
  <div class="wrap" style="max-width:820px">
    <p class="kicker">{E(faqK)}</p>
    <h2>{E(faqH)}</h2>
    {faq}
    {links}
  </div>
</section>"""

def jsonld(g, url, lang, home):
    items = [x for _, xs in g['groups'] for x in xs]
    start = g['listH'].replace(' ...', '')
    ld = {'@context': 'https://schema.org', '@graph': [
        {'@type': 'WebPage', '@id': url, 'url': url, 'name': g['title'], 'description': g['desc'], 'inLanguage': lang, 'isPartOf': {'@type': 'WebSite', 'url': home, 'name': 'Get Busted'}},
        {'@type': 'BreadcrumbList', 'itemListElement': [{'@type': 'ListItem', 'position': 1, 'name': 'Get Busted', 'item': home}, {'@type': 'ListItem', 'position': 2, 'name': g['menu'], 'item': url}]},
        {'@type': 'ItemList', 'name': g['title'].split(' - ')[0], 'numberOfItems': len(items), 'itemListElement': [{'@type': 'ListItem', 'position': i, 'name': f'{start} {x}'} for i, x in enumerate(items, 1)]},
        {'@type': 'FAQPage', 'mainEntity': [{'@type': 'Question', 'name': q, 'acceptedAnswer': {'@type': 'Answer', 'text': a}} for q, a in g['faq']]}]}
    return '<script type="application/ld+json">' + json.dumps(ld, ensure_ascii=False).replace('</', '<\\/') + '</script>'
