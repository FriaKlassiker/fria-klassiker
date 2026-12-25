# Hassel 1744, De libertate philosophandi I – översättningsunderlag

**Version:** 0.1 · **Datum:** 21 december 2026  
**Work-ID:** `05_Hassel_1744_De_libertate_philosophandi_I`  
**Syfte:** komplett, bildkontrollerat arbetsunderlag för svensk översättning med Gemma 27B inom projektet **Fria Klassiker**.  
**Status:** preliminär AI-kontrollerad arbetsbas granskad mot samtliga 36 delade faksimilsidor (inklusive 6 detaljbeskärningar). Inte en färdig kritisk utgåva.

## Så används underlaget i Gemma

Använd detta dokument tillsammans med arbetsbasen under `# Fullständig preliminär arbetsbas` för att producera tre tydligt åtskilda svenska leveransfiler:

1. **`svenska_textnara.md`** — textnära, begrepps- och syntaxtrogen översättning som ligger mycket nära den latinska argumentationen, bevarar alla sidmarkörer (`=== p001_pdf001_S ===` o.s.v.), alla originalnoter (`[ORIGINALNOT H-N01 ...]`) och alla kvarvarande osäkerhetsmarkörer (`[OSÄKER ...]`).
2. **`svenska_lasutgava.md`** — en idiomatisk, välskriven modern svensk läsutgåva utan krystad latinsyntax, men helt trogen källans filosofiska logik, negationer, kvantifikatorer, tidsfärg och sakliga distinktioner. Sidmarkörer och originalnoter ska fortfarande kunna spåras entydigt.
3. **`svenska_kommenterad.md`** — korta, sakliga och källförankrade redaktionella noter om verkets termer, historiska personer (t.ex. Bacon, Descartes, Hobbes, Grotius, Pufendorf, Thomasius, Leibniz, Wolff, Boyle, Newton), latinska/grekiska uttryck och källtextens tryckfel eller osäkerheter. Lägg aldrig in modern spekulativ bibliografi eller fria biografiska utsvävningar i själva författartexten.

**Obligatoriska regler för körningen:**
- **Följ arbetsbasens rättade sidordning** (`p007` → `p010` → `p011` → `p008` → `p009` → `p012`–`p036`), inte råfilernas felbundna filnamnsordning.
- **Bevara samtliga 36 sid-ID:n** exakt i formatet `=== pXXX_pdfYYY_Z ===`.
- **Bevara samtliga 5 originalnoter** (`H-N01`–`H-N05`) tydligt åtskilda från redaktionella noter.
- **Logga varje osäkerhet:** gissa aldrig över `[OSÄKER ...]`-markörer; för in alla översättningsval som kräver mänsklig granskning i en kort avslutande granskningslogg.

## Uppdrag och rekommenderad utgångspunkt

**Rekommenderad utgångspunkt:** Översätt **enbart** utifrån den bildkontrollerade arbetsbasen nedan, inte utifrån råa OCR-filer (`ppocrv6` eller `catmus`). Råfilerna innehåller felbundna blad (s. 2–3 och s. 4–5 omkastade), en horisontellt delad uppslagsdedikation (`p004`–`p005`), tappade huvudtitlar/mottagarnamn, tre förlorade grekiska nyckeltermer (`πολύσημος`, `πατροπαραδότου`, `κοσμογονία`) samt flera meningsändrande OCR-fel.

Avhandlingen utgör **första delen (*pars prior*)** av en planerad serie om friheten att filosofera. Den omfattar §§ I–VIII (tryckt s. [1]–30) och slutar efter den historiska översikten med Robert Boyle, Isaac Newton och slutformeln `SOLI DEO GLORIA.`. Översättningen ska inte antyda att verket är ofullständigt avskuret — den tryckta första delen är komplett i sig, medan de senare delarna inte ingår i detta arkiv.

## Verk, roller och omfattning

- **Titel på titelbladet:** *Disputatio academica, de libertate philosophandi, cujus partem priorem ...*
- **Preliminär svensk titel:** *Om friheten att filosofera, del I*
- **Preses:** Henrik Hassel, professor i vältalighet vid Kungliga akademien i Åbo (*Eloqvent. Profess. Reg. & Ord.*)
- **Respondent:** Jonas G. Dahlgren, smålänning (*S:æ R:æ M:tis Alumnus Jonas G. Dahlgren Smolandus*)
- **Lärosäte och disputationsdatum:** Kungliga akademien i Åbo, 14 april 1744 (*D. XIV. Aprilis Anni MDCCXLIV*)
- **Tryckare:** Johan Kiæmpe (*Joh. Kiæmpe, R. Acad. Typogr.*)
- **Författarskapsnotering:** Av titelbladet framgår rollfördelningen preses/respondent men inte vem som författat texten. Håll författarfrågan öppen i kommentarer (skriv t.ex. ”avhandlingen” eller ”Hassel och Dahlgren”).

| Del | Faksimil-ID (i riktig läsordning) | Tryckta sidor | Innehåll |
|---|---|---|---|
| Titelblad | `p001_pdf001_S` | Onumrerad | Huvudtitel, preses, respondent, disputationsdatum 14 april 1744, Åbo, Joh. Kiæmpe. |
| Dedikation I | `p002_pdf002_L`–`p003_pdf002_R` | Onumrerade | Latinprosadikation från Jonas G. Dahlgren till biskop Ericus Alstrin i Växjö. |
| Dedikation II | `p004_pdf003_L`–`p006_pdf004_L` | Onumrerade | Dedikationer till domprosten Olavus Osander (uppslagsövergripande `p004`–`p005`), prosten Ericus Fleege (Kimitoön), Växjö gymnasielektorer/konsistorieassessorer, prosten Nicolaus Colljander (Älghult & Hälleberga), kyrkoherden Jacobus Stocke (Näshult & Stenberga) samt prosten Nicolaus Grönqvist (Lenhovda & Ekeberga). |
| Avhandling: begreppsdel (§§ I–III) | `p007_pdf004_R`, `p010_pdf006_L`, `p011_pdf006_R`, `p008_pdf005_L` | s. [1]–4 | § I definition av *libertas philosophandi* och *facultas*; § II dess motsats *servitus* (grov och finare träldom); § III frihetens nödvändighet för vetenskapernas tillväxt. |
| Avhandling: forntid (§§ IV–VI) | `p008_pdf005_L`, `p009_pdf005_R`, `p012_pdf007_L`–`p018_pdf010_L` | s. 4–12 | § IV orientalerna (egyptier, kaldéer, perser, indier); § V grekerna (Thales, Pythagoras, Platon, Aristoteles, Sokrates rättegång); § VI romarna (republiken och kejsartiden, Cicero, Seneca). |
| Avhandling: medeltid och papism (§ VII) | `p018_pdf010_L`–`p024_pdf013_L` | s. 12–18 | § VII frihetens undergång under den påvliga monarkin, Virgilius av Salzburg, förbud mot statslära och naturvetenskap, skolastiken, universaliestriden (nominalister/realister), fem punkter mot skolastisk metafysik och moralfilosofi (inkl. jesuitisk probabilism), men med erkännande (Grotius, Leibniz) av enstaka guldkorn. |
| Avhandling: nyare tid (§ VIII) | `p024_pdf013_L`–`p036_pdf019_S` | s. 18–30 | § VIII frihetens återkomst efter 1453, boktryckarkonsten, Luther och Erasmus, filologi/kritik, Francis Bacon, Descartes (förtjänster och kritik mot hypotetisk *κοσμογονία*), Hobbes (balanserad kritik och erkännande), Grotius, Pufendorf, Thomasius, Leibniz, Christian Wolff (kritik mot matematisk metod på hypotetisk grund), Robert Boyle och Isaac Newton. Slutformel `SOLI DEO GLORIA.`. |

## Argumentationen som översättningen måste bevara

Översättningen måste vårda nedanstående logiska, filosofiska och retoriska strukturer utan att jämna ut dem:

1. **Normativ kontra fysisk *facultas* (§ I, s. [1]–2):** Ordet *facultas* är uttryckligen mångtydigt (`πολύσημος`). Här avses **inte** själens fysiska förmåga (*potestas*) att rikta sin uppmärksamhet, utan den **rättmätiga befogenheten** att utan befogad tillrättavisning (*licite & sine justa reprehensione*) dela sin verkliga övertygelse med andra. Sanningen själv beror inte av människans vilja, men rätten att yttra sitt omdöme gör det.
2. **Två slags ofrihet (*servitus*) (§ II, s. 2–3):** Dels grov träldom (*servitus crassa*) genom yttre tvång och förbud, dels en finare men lika skadlig träldom (*servitus subtilior*) när människor frivilligt svär på läromästarnas ord (*jurant in verba Magistrorum*). Förnuftet är frihetens själ (*Anima quippe libertatis est ratio*).
3. **Kunskapens ofullbordan som argument för frihet (§ III, s. 3–4):** Ingen enskild tidsålder ska någonsin uttömma sanningen (*nulla erit ætas, quæ veritatem exhauriet*). Därför är tankefrihet ett nödvändigt villkor för vetenskapernas tillväxt (*augmenta scientiarum*).
4. **Konfessionellt präglad historisk båge (§§ IV–VII, s. 4–18):** Bevara verkets tydliga 1700-talslutherska perspektiv på *Papismus* och *Monarchia Papistica* utan att neutralisera polemiken till modern ekumenik. Bevara även nyanseringen i slutet av § VII (s. 18): skolastiken döms hårt i fem numrerade punkter (I–V), men med uttryckligt undantag för det ”guld” som Grotius och Leibniz funnit i ”skolastikernas dynghög” (*ex hoc sterqvilinio*).
5. **Balanserade omdömen om nyare tidens filosofer (§ VIII, s. 18–30):** Texten bygger genomgående på kontrastiva ”visserligen … men”-konstruktioner (`quidem ... sed`, `non solum ... sed`, `licet ... tamen`). Särskilt känsliga är:
   - **Erasmus (s. 20):** gjorde stor nytta *fastän han inte med yttre bekännelse var ansluten* (`quamvis externa professione non esset addictus`) till den renade läran.
   - **Descartes (s. 23–24):** hyllas för att ha krossat auktoritetstron, men kritiseras för att ha satt hypoteser i stället för sanning (bl.a. hans *κοσμογονία*) och för en dunkel pneumatologi.
   - **Hobbes (s. 24–25):** klandras för missbruk av friheten i stats- och naturrätten, men erkänns för skarp människokännedom — utan honom hade andra (bl.a. Pufendorf) inte funnit (*non reperissent*) många viktiga insikter.
   - **Thomasius (s. 26–27):** hyllas för kampen mot vidskepelse och religionsförföljelser, men kritiseras för att i naturrätten ersätta *lex* (lag) med *consilium* (råd).
   - **Christian Wolff (s. 28–29):** hyllas för ordning, klarhet och stil, men kritiseras skarpt för att hypoteser *inte upphör* (`non desinunt`) att vara hypoteser bara för att de kläs i matematisk metod.
6. **Citatgränser och originalnoter:** Bevara skillnaden mellan författarens egen text, anförda auktoriteter (t.ex. Cicero, Seneca, Stanley, Plutarchos, Lactantius, Salmasius, Bacon, Grotius, Pufendorf, Leibniz) och de fem tryckta fotnoterna (`H-N01`–`H-N05`).

## Termbank för denna text

Samma 31 termer levereras maskinläsbart i `05_Hassel_1744_De_libertate_philosophandi_I_termer_v0.1.csv`.

| Latin / källterm | Rekommenderad svenska | Avgränsning och belägg |
|---|---|---|
| `libertas philosophandi` | frihet att filosofera | Verkets huvudbegrepp; definieras i § I som rätten att utan befogad tillrättavisning meddela sin verkliga övertygelse i filosofiska frågor (p007_pdf004_R). |
| `facultas (πολύσημος)` | rättighet, befogenhet | I § I uttryckligen avgränsad från fysisk förmåga: betecknar det som kan göras lovligen och utan rättmätigt klander (p007_pdf004_R). |
| `veram animi sententiam` | sin verkliga övertygelse / uppfattning | Inre omdöme om sant och falskt; inte blott känslostämning (§§ I–III, p007, p010, p011). |
| `ratiocinatio` | förnuftsslut, resonemang | Ställs i § I vid sidan av experientia som kunskapskälla (p007_pdf004_R). |
| `experientia` | erfarenhet | Både kunskapskälla i § I, historisk erfarenhet i § IV (experientiam temporum) och empirisk grund mot Descartes/skolastiken i §§ VII–VIII (p007, p008, p023, p029). |
| `servitus (crassa / subtilior)` | träldom, ofrihet (grov / finare) | Två former i § II och § V: yttre tvång (servitus crassa) och frivillig auktoritetsbundenhet (servitus subtilior) (p010, p011, p015). |
| `sectarii` | sekterister, skolbundna anhängare | De som svär på läromästarnas ord (jurant in verba Magistrorum) och avvisar egna framsteg (§§ II, III, V, p008, p010, p015). |
| `ratio / dictamina rationis` | förnuft / förnuftets bud | I § II kallas förnuftet frihetens själ (Anima quippe libertatis est ratio); skilj från ratio = skäl, metod eller statsräson (ratio status, s. 15) (p011, p021). |
| `auctoritas` | auktoritet | Motsats till rationes i § II; i §§ VII–VIII även påvlig eller aristotelisk auktoritet (p011, p019, p027, p030). |
| `in foro philosophico` | inför filosofins domstol / på filosofins område | Juridisk metafor i § II för vad som gäller som ofrihet inom filosofin (p011_pdf006_R). |
| `dogmata / placita / scita` | lärosatser / läror / lärobestämmelser | Används om filosofiska och kyrkliga lärosatser utan nödvändigtvis modern nedsättande klang (§§ II, V, VII, VIII). |
| `augmenta / incrementa scientiarum` | vetenskapernas tillväxt / framsteg | Centralt framstegsbegrepp i §§ III, VI, VII och VIII (särskilt om Bacon och slutorden s. 30) (p011, p008, p024, p027, p036). |
| `traditio πατροπαράδοτος` | fäderneärvd tradition | Grekisk term efter Thomas Stanley om kaldéernas överföring från far till son (§ IV, p012_pdf007_L). |
| `symbola / characteres hieroglyphici` | sinnebilder / hieroglyfiska skrivtecken | Om egyptiernas esoteriska respektive exoteriska undervisningsmetod (§ IV, p009, p012). |
| `Res literaria / Respublica literaria` | den lärda världen / den lärda republiken | Det lärda samfundet och vetenskapernas gemenskap (§ V p013; om Bacon i § VIII p028). |
| `Papismus / Monarchia Papistica` | papismen / den påvliga monarkin | Konfessionellt lutherskt-polemiskt nyckelbegrepp i §§ VII–VIII; behåll tidens polemiska valör utan att modernisera till neutralt 'katolicism' (p018–p021, p026). |
| `ratio status` | statsräson | Politisk fackterm i § VII om påvemaktens intresse av att undertrycka statsläran (p021_pdf011_R). |
| `Scholastici` | skolastikerna | Medeltidens skolfilosofer; skarp kritik i § VII men med nyanserande hänvisning till Grotius och Leibniz (p021–p024, p026, p030). |
| `universalia (Nominales / Reales)` | allmänbegrepp (nominalister / realister) | Universaliestriden i § VII: om allmänbegreppen endast finns i förståndet eller har grund i tingen själva (p022_pdf012_L). |
| `entitates / hæcceitates` | entiteter / haecceiteter (dettaheter) | Polemiskt anförda skolastiska abstraktioner i § VII (p023_pdf012_R); behåll facktermerna med kort kommentar. |
| `Theologia naturalis` | naturlig teologi | Guds- och skapelsekunskap grundad i erfarenhet och världsbetraktelse, i motsats till rent abstrakt metafysik (§ VII, p023_pdf012_R). |
| `Pneumatologia / pneumatica` | pneumatologi / andelära | Tidigmodern disciplin om andar, Gud och själen (§ VII p023; om Descartes p030; om Thomasius p032). |
| `probabilismus Jesuiticus (tryckt: probalismo)` | jesuitisk probabilism | Kasuistisk morallära som författaren angriper som moralisk skepticism i § VII (p024_pdf013_L). |
| `postliminio` | genom återvändandets rätt / på nytt återinförd | Romerskrättslig term använd bildligt i § VIII om frihetens återkomst till Europa (p024_pdf013_L). |
| `Critica & Philologia` | textkritik och filologi | Renässansens och reformationens källkritiska och språkliga studier (§ VIII, p027_pdf014_R). |
| `hypotheses / hypothetica` | hypoteser / hypotetiska antaganden | Central kritik mot både Descartes (κοσμογονία) och Christian Wolff: hypoteser blir inte matematisk visshet genom yttre form (§ VIII, p029, p033–p035). |
| `Jus naturæ / lex naturæ` | naturrätt / naturlag | Centralt i § VIII om Grotius, Pufendorf och kritiken mot Thomasius (som sätter consilium i stället för lex) (p031–p032). |
| `principia justi, honesti & decori` | principerna för det rätta, det hedervärda och det passande | Thomasius kända tredelning i praktisk filosofi, här kritiserad som otillräcklig (§ VIII, p032_pdf017_L). |
| `Harmonia præstabilita / monades` | förutbestämd harmoni / monader | Leibniz metafysiska system i § VIII, nämnt tillsammans med nexus rerum och den bästa av världar (p033_pdf017_R). |
| `methodus mathematica` | matematisk metod | Christian Wolffs stränga deduktiva framställningssätt i filosofin, som enligt texten inte i sig ger matematisk visshet (§ VIII, p034_pdf018_L). |
| `methodus fluxionum / calculus integralis & differentialis` | fluxionsmetoden / integral- och differentialkalkylen | Newtons och Leibniz matematiska upptäckter i § VIII (p033, p036). |

## Viktiga läsbeslut och kvarvarande osäkerheter

Samtliga 36 faksimilsidor har kontrollerats visuellt, och 50 dokumenterade läsbeslut lagras i `05_Hassel_1744_De_libertate_philosophandi_I_lasbeslut_v0.1.json`. De viktigaste besluten som styr översättningen är:

- **Rättad sidordning:** `p010`–`p011` (tryckt s. 2–3) flyttade före `p008`–`p009` (tryckt s. 4–5).
- **Återställda grekiska nyckeltermer:** `πολύσημος` (s. [1]), `πατροπαραδότου` (s. 6) och `κοσμογονία` (s. 23).
- **Återställda namn och titlar:** `LIBERTATE PHILOSOPHANDI`, `HENRICI HASSEL`, `Dn. ERICO ALSTRIN`, `D. OLAVO OSANDRO` (uppslagsövergripande dedikation), samt sockennamnen `Hitis, Dragsfiärd & Wästanfiärd`, `Elghult & Helleberga`, `Näshult & Stenberga` och `Lenhofda & Ekeberga`.
- **Rättade meningsbärande OCR-fel:** bl.a. `sensum` (ej `senium`, s. 15), `fetus` (ej `ferus`, s. 19), `osor` och `non esset addictus` (s. 20), `viæ` (ej `vix`, s. 23), `non reperissent` (ej `non perissent`, s. 25), `non desinunt` (s. 28) och `didicit` / `promoveret` (s. 29).

**Kvarvarande öppna frågor (4 st, inget helt `[OLÄST]`):**
1. **`H-VIII-01` (`p026_pdf014_L`, s. 20):** `[OSÄKER H-VIII-01]` på `olim` (delvis täckt av bläckfläck; staplar och sammanhang stödjer `olim`).
2. **`H-N05-TITEL` (`p021_pdf011_R`, s. 15):** förkortad nothänvisning `ad tabul Cebet;` (troligen *Tabula Cebetis*) behålls oförkortad i källtexten.
3. **`H-KUSTOD-23` (`p029_pdf015_R`, s. 23):** kustod `mi-` mot `itaque` på s. 24 (troligt sättarfel i kustoden; obruten mening).
4. **`H-ORIG-TYPOS`:** originaltryckets egna sättarfel (`obseravntiæ`, `extitatus`, `vertutis`, `trediderunt`, `trasmigrarent`, `Plutrach.`, `Methaphysicam`/`methaphysicis`, `probalismo`, `principum`, `origene`) är bevarade med redaktionella noter i arbetsbasen och ska översättas efter avsedd form men noteras kort i kommentaren.

## Färdig verkspecifik instruktion till Gemma

```text
Du översätter nu 1700-talsavhandlingen Henrik Hassel (preses) / Jonas G. Dahlgren (respondent),
"Disputatio academica, de libertate philosophandi, cujus partem priorem..." (Åbo, 14 april 1744)
från latin till svenska för projektet Fria Klassiker.

ARBETSMATERIAL OCH REGLER:
1. Utgå uteslutande från källtexten under rubriken "# Fullständig preliminär arbetsbas" nedan.
   Följ exakt den rättade sidordning som ges där (p007 -> p010 -> p011 -> p008 -> p009 -> p012..p036).
2. Producera tre filer:
   - svenska_textnara.md (begrepps- och syntaxnära översättning med alla sidmarkörer, originalnoter och osäkerhetsmarkörer bevarade)
   - svenska_lasutgava.md (välskriven modern svensk läsutgåva utan att tunna ut filosofisk precision, negationer, kvantifikatorer eller 1700-talets polemiska valör)
   - svenska_kommenterad.md (korta, sakliga noter om facktermer, grekiska ord, historiska personer, originalnoter H-N01..H-N05 och originaltryckets sättarfel)
3. Bevara samtliga sidmarkörer exakt i formatet === pXXX_pdfYYY_Z ===.
4. Bevara samtliga 5 originalnoter (H-N01..H-N05) tydligt skilda från redaktionella kommentarer.
5. Följ termbanken i detta dokument konsekvent (särskilt libertas philosophandi, facultas/potestas,
   servitus crassa/subtilior, sectarii, ratio status, Papismus, Scholastici, universalia,
   Theologia naturalis, Pneumatologia, probabilismus, hypotheses, methodus mathematica).
6. Återge de tre grekiska termerna (πολύσημος, πατροπαραδότου, κοσμογονία) både med svensk
   översättning och grekisk källform vid första förekomsten.
7. Bevara författarnas kontrastiva och nyanserade omdömen (t.ex. om skolastiken, Erasmus,
   Descartes, Hobbes, Thomasius och Christian Wolff) utan att vända negationer eller jämna ut
   förbehåll.
8. Gissa aldrig över [OSÄKER ...]-markörer (t.ex. H-VIII-01 "olim"). Bevara osäkerhetsmarkeringen
   i textnära versionen och för in alla svåra översättningsval i en kort avslutande granskningslogg.
9. Anta inte att preses eller respondent ensam skrivit texten; håll författarskapsfrågan öppen.
```

# Fullständig preliminär arbetsbas

ARBETSBAS FÖR ÖVERSÄTTNING, v0.1, 2026-12-21
Verk: Henrik Hassel (preses) / Jonas G. Dahlgren (respondent), Disputatio academica, de libertate philosophandi, cujus partem priorem ..., Åbo 1744 (14 april 1744, tryckt hos Joh. Kiæmpe).
Work-ID: 05_Hassel_1744_De_libertate_philosophandi_I
Status: preliminär AI-granskad lästext kontrollerad mot samtliga 36 delade faksimilsidor (p001_pdf001_S–p036_pdf019_S) inklusive 6 detaljbeskärningar. Inte en färdig diplomatisk eller mänskligt slutkollationerad kritisk utgåva.
Källor: 36 delade sidbilder i pages_split/*.jpg, jämförda med PP-OCRv6 och CATMuS samt disagreement_report.json.
Normalisering: långt s (ſ) återges som s; säkra radslutsavstavningar inom sida har sammanfogats; radbrytningar inom stycken har avlägsnats i löptext. Æ/æ, Œ/œ, qv/qu och & behålls enligt trycket. Grekiska ord som tappats av OCR har återställts i polytonisk grekiska från faksimilet. Sidövergång i avstavat ord visas med bindestreck och ska sammanfogas vid översättning. Kustoder och arksignaturer (A, A 2, B, B 2, C, C 2, D, D 2) återges inte som löptext. Originalnoter har unika redaktionella ID ([ORIGINALNOT H-N01]–[ORIGINALNOT H-N05]). Redaktionella anmärkningar och kvarvarande osäkerheter står inom hakparentes och ska inte översättas som originaltext.
Viktig strukturupplysning: i det skannade exemplaret är blad A2 (tryckt s. 2–3 = p010_pdf006_L–p011_pdf006_R) och blad A3 (tryckt s. 4–5 = p008_pdf005_L–p009_pdf005_R) felbundna i omvänd ordning. Arbetsbasen återger texten i riktig läsordning (s. [1], 2, 3, 4, 5, 6–30) med bevarade faksimil-ID:n. Den översta dedikationen på p004–p005 (till Olavus Osander) löper över uppslaget och återges sammanfogad under p004_pdf003_L.

=== p001_pdf001_S ===
[REDAKTION: Titelblad; handskrivet arkivnummer "4." och svagt "66" i övre högermarginalen återges inte som tryckt text.]
Adsit Favor Jehovæ!
DISPUTATIO ACADEMICA,
De
LIBERTATE PHILOSOPHANDI,
Cujus
Partem PRIOREM,
Cum consensu Ampl. Facult. Phil. Acad. Aboëns.
Sub PRÆSIDIO
HENRICI HASSEL,
Eloqvent. Profess. Reg. & Ord.
Libere Philosophantium examini modeste submittit,
S:æ R:æ M:tis ALUMNUS
JONAS G. DAHLGREN
Smolandus.
D. XIV. Aprilis Anni MDCCXLIV.
Loco horisqve solitis.
ABOÆ, Excud. Joh. Kiæmpe, R. Acad. Typogr.

=== p002_pdf002_L ===
[REDAKTION: Onumrerad latinsk dedikation I, del 1 av 2, till biskop Ericus Alstrin i Växjö.]
S:æ R:æ M:tis
MAGNÆ FIDEI VIRO,
Reverendissimo Patri ac Domino,
Dn. ERICO ALSTRIN,
S.S. Theologiæ DOCTORI Celeberrimo, Diœceseos Wexionensis EPISCOPO Eminentissimo, venerandi Consistorii Ecclesiastici ibidem PRÆSIDI Gravissimo, Gymnasiorum Scholarumqve per Diœcesin EPHORO & ANTISTITI Vigilantissimo,
MÆCENATI MAXIMO.

Dubius omnino haesi, an pagellas hasce incomptas, proprioque destitutas nitore, Nomini Tuo, Reverendissime Præsul, Celeberrimo, consecrare auderem; fama tamen singularis gra-

=== p003_pdf002_R ===
[REDAKTION: Onumrerad latinsk dedikation I, del 2 av 2; gra- + tiæ = gratiæ.]
tiæ Tuæ, qua Musarum alumnos excipere soles, spem mihi attulit certissimam, Te, Reverendissime Pater, specimen hoc juvenile, qualecunque sit, ad pedes Tuos, ut testimonium perpetuæ venerationis & obseravntiæ [REDAKTION: trycket har obseravntiæ för observantiæ], depositum, serena & benigna adspecturum fore fronte. Hac igitur fiducia extitatus [REDAKTION: trycket har extitatus för excitatus], pagellas hasce & me measque fortunas, misero patriæ fato non ita pridem implicatas, favori Tuo humillime commendo. Mearum erit partium, Deum calidissimis sollicitare precibus, velit Te, Mæcenas Maxime, cum Nobilissima Familia salvum & incolumem in multos Nestoreosque annos conservare.

REVERENDISSIMI NOMINIS TUI
Devotissimus cliens
JONAS G. DAHLGREN.

=== p004_pdf003_L ===
[REDAKTION: Onumrerad latinsk dedikation II, vänstersida. Översta dedikationen till Olavus Osander löper typografiskt över hela uppslaget p004_pdf003_L–p005_pdf003_R och återges här sammanfogad för korrekt läsordning; övriga adressater följer sidvis.]
Maxime Reverendo atque Amplissimo Domino,
D. OLAVO OSANDRO,
S.S. Theologiæ DOCTORI Celeberrimo, Wexionensis Diœceseos Archi-PRÆPOSITO dignissimo, & ven. Consistorii Ecclesiastici Pro-PRÆSIDI æqvissimo,
MÆCENATI MAGNO.

Viro Admodum Reverendo nec non Præclarissimo Domino,
Mag. ERICO FLEEGE,
Ecclesiarum, qvæ Deo in Kimito, Hitis, Dragsfiärd & Wästanfiärd colliguntur, PASTORI meritissimo, & adjacentis districtus PRÆPOSITO dignissimo, ut per triennium & ad huc nutritio propensissimo, ita Patrono ac Promotori certissimo, qvovis observantiæ cultu ad cineres usqve devenerando.

Viris Admodum Reverendis atque Præclarissimis
DOMINIS MAGISTRIS,
S.S. Theologiæ & Philosophiæ in Regio Gymnasio Wexionensi LECTORIBUS dexterrimis, Consistorii Ecclesiastici ADSESSORIBUS æqvissimis, ut antea Præceptoribus meis fidelissimis, ita & nunc Patronis & Promotoribus optimis, omni honoris genere proseqvendis.

=== p005_pdf003_R ===
[REDAKTION: Onumrerad latinsk dedikation II, högersida. Högerhalvan av dedikationen till Olavus Osander är sammanfogad under p004_pdf003_L ovan.]
Admodum Reverendo ac Præclarissimo Domino,
Mag. NICOLAO COLLJANDRO,
Ecclesiæ in Elghult & Helleberga PASTORI meritissimo, & vicini districtus PRÆPOSITO adcuratissimo, ut antea Præceptori fidelissimo, ita jam Patrono propensissimo venerabunda mente suspiciendo.

Admodum Reverendo & Præclarissimo
Dno Mag. JACOBO STOCKE,
In Näshult & Stenberga PASTORI [REDAKTION: slitet T i trycket, liknar PASIORI] meritissimo, Promotori & Evergetæ certissimo, qvavis observantia venerando.

=== p006_pdf004_L ===
[REDAKTION: Onumrerad latinsk dedikation II, avslutning.]
Plurimum Reverendo & Præclarissimo
Dn. Mag. NICOLAO GRÖNQVIST,
In Lenhofda & Ekeberga PASTORI meritissimo, Fautori pia mente colendo.

Tentamen hocce levidense, Vobis, Mæcenas, Patroni, Promotores, Benefactores & Fautores, optimi, benignissimi, qualecunque sit, in gratissimi animi pignus, ob varia sibi collata beneficia, qva decet reverentia & pietate, dat, dicat, dedicat.

Max. Admod. Plur. Rever. Ampl. Præcl.
NOMINUM VESTRORUM
Humillimus & observantissimus cultor
JONAS G. DAHLGREN.

=== p007_pdf004_R ===
[REDAKTION: Tryckt s. [1], arksignatur A. Huvudtexten börjar med § I.]
§. I.
Per Libertatem philosophandi intelligimus facultatem de rebus philosophicis veram animi sententiam cum aliis communicandi: Vox quidem facultatis πολύσημος est, hic autem in eo sensu accipitur, ut designet id, quo aliquid licite & sine justa reprehensione fieri potest, qui significatus nec infrequens est apud Optimos scriptores Latinos. Quid sit philosophia & res philosophicæ, qui vel tantillum literis operam dedit, fugere potest neminem. Animi sensa sive ore sive calamo, sive alio quocunque modo pandantur, nobis hic perinde est.

In potestate quidem hominis est situm, attentionem ad varia objecta convertere, sed quod verum esse deprehendit, sive per experientiam, sive per ratiocinationem, id pro fal-

=== p010_pdf006_L ===
[REDAKTION: Tryckt s. 2. Följer direkt efter p007_pdf004_R (s. [1]); i skanningen felbunden efter p008–p009 (s. 4–5). fal- + so = falso.]
so habere neqvit & contra. Quare veritas in se spectata libertati humanæ non subjacet. Id vero penes hominem est, suum de vero & falso judicium prodere vel supprimere, vel etiam contrarium proferre; adeoque hic locus omnino conceditur libertati.

Hac igitur qui gaudet, aliis aperire potest, quid verum sibi, quid falsum de rebus videatur, imo suam proponere sententiam, prout ipsi visum fuerit.

§. II.
Oppositum vero ejus, seu servitus est: quando quis libertate philosophandi non fruitur, sed cogitur alienam sententiam tanquam veram defendere, utut a veritate maxime abhorreat, & plane ei contraria videatur. Servitutem hanc crassam serviunt omnes, qui necessitate quadam adducti certa quædam dogmata profitentur. Verum dantur quoque alii, qui nulla urgente necessitate externa, cœco quodam affectu occupati, huic vel isti sectæ ita se addicunt, ut ab ejus placitis ne latum quidem unguem discedant. Atque hi, licet nihil proferant ab animi sententia alienum, eorum tamen condi-

=== p011_pdf006_R ===
[REDAKTION: Tryckt s. 3, arksignatur A 2. Följer direkt efter p010_pdf006_L (s. 2). condi- + tio = conditio.]
tio servituti æquipollet, in quantum auctoritati magis, quam rationibus obtemperant. Anima quippe libertatis est ratio, unde quæ præter ejus dictamina judicium determinant momenta, in foro saltem philosophico servitutem redolent. Et quæ quis sponte amplectitur, illis quoque tenacius inhæret, quam quæ coactione externa obtruduntur.

§. III.
Libertatem philosophandi maxime necessariam esse certissimis rationibus adstrui potest. Amplissime omnino patet Philosophia. Imo ad omnia, quæ unquam existunt, se extendit. Hinc pro multiplici objectorum varietate, plurimis quoque constat disciplinis. In singulis earum infinita occurrit veritatum multitudo. Has eruere non unius hominis est opus, sed multi in id operam conferre debent. Qui autem veram animi sententiam detegere non audet, quidquid cogitaverit, penes ipsum sepultum jacet, & cum suo auctore occidit. Nec ulla erit ætas, qua omnis, quæ exstat veritas in possessionem generis humani devenerit. Nova semper quærenda sunt scientiarum augmenta.

=== p008_pdf005_L ===
[REDAKTION: Tryckt s. 4. Följer direkt efter p011_pdf006_R (s. 3), kustod Hæc; i skanningen felbunden före p010–p011 (s. 2–3).]
Hæc autem exspectari non possunt, nisi ab illis, qui quod invenerant in publicum edere, adeoque in communes societatis humanæ usus proferre sustinent. Nec majora incrementa scientiæ sibi polliceri possunt a sectariis. Hi namque jurant in verba Magistrorum, quorum ubi mentem perceperint, pedem ulterius proferre piaculum ducunt.

§. IV.
Quæ jam de necessitate Libertatis philosophandi adduximus, multum accipiunt lucis ubi experientiam temporum in subsidium vocaverimus. Imprimis autem ad Orientales attentionem convertere juvabit. Hi enim primi omnium philosophiam excoluerunt, & cum aliis deinde populis communicarunt. Quin autem in oriente olim floruerint scientiæ philosophicæ non est dubium, licet nulli eorum libri ad nostram ætatem pervenerint. Artes variæ ad illam provectæ perfectionem, qua tantum vitæ cultum, ornatum, imo splendorem producere valuerunt, sine scientiarum mathematicarum & physicarum subsidio ne fingi quidem possunt. Neque credibile est tam vasta imperia tanto temporis spa-

=== p009_pdf005_R ===
[REDAKTION: Tryckt s. 5. Följer direkt efter p008_pdf005_L (s. 4). spa- + tio = spatio.]
tio stare potuisse, absque solida morum doctrina & politica. Quid? quod Græci, qui internecino quodam odio orientales persequebantur, & per contemtum barbaros vocitabant, eruditionis gloriam illis concedere coacti fuerint. Et confessionem hanc res ipsa extorsit. Multi namque eorum, philosophiæ discendæ caussa adierunt orientem, viros ibi doctos convenerunt, eorumque institutione usi, quam adquisiverant scientiam in patria propagarunt. Id constat de Pytagora, Platone, Aristotele, Euclide, Epicuro, ut ceteros prætereamus. Quemadmodum ex hisce liquet scientias in oriente viguisse, ita disquirendum nobis est ulterius, an ibi exstiterit Libertas Philosophandi. Apud Ægyptios (:nam & hos ad orientales referimus:) iidem erant & philosophi & sacerdotes. Horum ubique magna erat auctoritas, & quidam eorum, regibus ipsis etjam a consiliis erant. Auditoria, ubi docebant erant templa, ut doctrinam eo magis publicam facerent. Methodus eorum docendi erat duplex. Aut enim clare atque perspicue proponebant sapientiam, aut obscure sive per symbola. Res ad philosophiam pertinentes cla-

=== p012_pdf007_L ===
[REDAKTION: Tryckt s. 6. Följer direkt efter p009_pdf005_R (s. 5). cla- + ris = claris.]
ris verbis docebant; arcana vero religionis characteribus involvebant hieroglyphicis, ut paucis nota eo plus venerationis haberent. De Chaldæis notamus, quod apud illos parentes ipsi filios erudiverint, ut scientia hic propagata fuerit ope traditionis πατροπαραδότου, ut loquitur Stanlejus, Part. XII. Cap. VIII. Præterea Philosophi amplissimis muneribus fungebantur. Institutioni autem huic privatæ vacabant, quantum per negotia publica licuit. Philosophi apud Persas, tantæ fuerunt dignationis eorumque doctrinæ, ut nemo ad rempublicam accesserit, nisi prius hisce scientiis probe fuerit instructus. Ex hisce jam positis consequitur, Philosophis orientalibus indultum fuisse libere philosophari. Nam cum in tanta constituti fuerint dignitate, quis impediret, quo minus quod de rebus philosophicis sentiebant, libere profiterentur? Neque ulla ostendi potest ratio in contrarium. Nec enim periculum erat, ne quid proferrent, reipublicæ noxium, quum in illa versarentur luce, ut partim propria experientia, partim usu & convictu eorum, qui publica administrabant negotia, quid societati humanæ & civili proficuum esset vel damno-

=== p013_pdf007_R ===
[REDAKTION: Tryckt s. 7. damno- + sum = damnosum.]
sum optime perdiscere potuerint. Quin autem Patres tam libere, quam sincere cum filiis egerint, vel nobis tacentibus res ipsa loquitur.

§. V.
Quemadmodum Græci ab orientalibus hauserunt philosophiam, quod §. proxime superiori innuimus; ita nec in Græcia minor quam in Oriente exstitit libertas philosophandi. Multi admodum hic philosophiæ operam dederunt; nec ulla datur ejus pars, in qua excolenda & perficienda non elaboraverint Græci. Et quæ penes hunc populum diu viguit libertas Reipublicæ, spiritum quoque suum in Rem literariam & philosophiam transfudit. Tanta itaque opinionum ac dogmatum varietas & multitudo hic prodiit, tot fabricata sunt systemata philosophica, ut vix locum in orbe invenire liceat, ubi luxurians adeo ejusmodi novitatum extiterit proventus. Hasce autem doctrinas non privata solum institutione discipulis tradebant, verum etjam literis consignabant, & consignatas in publicum edebant, imo quacunque data occasione propagabant. Socrates quidem habuit

=== p014_pdf008_L ===
[REDAKTION: Tryckt s. 8.]
scholam, quam discipuli magno numero frequentabant; idem nihilominus & loca ambulationibus destinata adiit, & in foro ambulavit, & eo se contulit, ubi inter plurimos versaretur. Nec ullam neglexit occasionem scientiæ & vertutis [REDAKTION: trycket har vertutis för virtutis] aliis instillandæ. Libros non scripsit, dogmata vero ejus posteritati trediderunt [REDAKTION: trycket har trediderunt för tradiderunt] discipuli Xenophon & Plato; quamvis hic in dialogis, quibus Socratem inducit loquentem, multa de suo ingenio addat, quæ nunquam ab illo tradita fuerant; unde Socrates, Lyside Platonis lecto, quam multa inquit de me hic mentitur adolescens. Æstimabatur Socrates ut Parens quidam philosophiæ Græcanicæ; quum sequioris ætatis Philosophi non pauci aliquid saltem de doctrina ejus decerptum magisque excultum suis systematibus insererent. Sic ex more Socratis de quocunque argumento in utramque partem disserendi, hoc maxime arripuit Arcesilas, nihil esse certi, quod aut sensibus aut animo percipi possit. Sic Aristoteles, sic Zeno, sic Epicurus & alii quædam ex Socrate desumserunt. Hoc tamen non efficit eos sectarios. Nam exigua admodum erat doctrinæ eorum portio,

=== p015_pdf008_R ===
[REDAKTION: Tryckt s. 9, arksignatur B.]
quam acceperant mutuam, vel potius cui inveniendæ occasionem a Socrate habuerant. Nec tamen in Græcia defuerunt Sectarii. Multi enim exstiterunt, qvi vel Pythagoram, vel Platonem, vel Aristotelem, vel Zenonem vel Epicurum, aliosve Philosophos ita sequebantur, ut ne latum quidem ungvem ab eorum scitis deflexerint. Et hi secundum dicta §. II. servituti isti subtiliori obnoxii fuerunt. Sed objiciat aliquis, exemplo Socratis refutari, quæ de libertate philosophandi apud Græcos adduximus. Ideo enim supplicio mortis affectus perhibetur Socrates, quod ea de DEO rebusque divinis docuit, quæ fabulis Philosophorum, & erroribus vulgi contrariabantur. Sed hic erat prætextus, quo usus est Anytus odium ob caussam privatam in Socratem conceptum expleturus. Neque hoc unum ipsi intentabatur crimen, quin potius plurium, licet falso reus agebatur. [NOT H-N01] Nec parum ad damnationem contulit nimia sui & vitæ innocenter actæ confidentia, qua more consueto caussam agere apud judices detrectabat. Quid? quod vix ullum detur systema

[ORIGINALNOT H-N01 | tryckt *] Confr. Stanlejus, Part: III. Cap. IX.

=== p016_pdf009_L ===
[REDAKTION: Tryckt s. 10.]
philosophicum, quod cum figmentis Poëticis & religione vulgi pagani consistere posset.

§. VI.
Progredimur jam ad Romanos. His olim suspectum erat philosophiæ studium, quod vererentur, ne eo imbelles & legibus minus obsequentes redderentur cives. [NOT H-N02] Hunc vero metum inanem fuisse mox intelligebant. Inprimis Græcia in provinciæ formam redacta, cum incolis ejus frequentius & vitæ & negotiorum commercium intercessit Romanis; unde factum, ut artes Græcanicæ & præsertim philosophia sensim ad eos trasmigrarent [REDAKTION: trycket har trasmigrarent för transmigrarent]. In Græciam filios Eloquentia & philosophia instruendos miserunt Romani. Romam venerunt Græci Philosophi, ibique docuerunt. Et qui primi Romanorum se philosophiæ adplicuerunt, non erant homines e vulgo, sed primarii in civitate viri, ut E. g. Cato, Brutus, Lucullus, Cicero aliique. Quin autem hi magna gavisi fuerint libertate philosophandi, eo minus est dubitandum, quo acriores erant vindices publicæ libertatis præser-

[ORIGINALNOT H-N02 | tryckt *] Plutrach. [REDAKTION: trycket har Plutrach. för Plutarch.] in vita Catonis cens.

=== p017_pdf009_R ===
[REDAKTION: Tryckt s. 11, arksignatur B 2. præser- + tim = præsertim.]
tim Brutus & Cato. Nec post mutatam regiminis formam & introductam monarchiam in angustias redacta est philosophia. Octav. Augustus artium ingenuarum & philosophiæ maximus erat Patronus. Vespasianus constituit publicos Professores, iisdemqve salaria addixit. M. Aur. Antoninus non solum philosophiæ ejusq; cultoribus favit, sed ipse quoque insignis erat Philosophus, & scripta consignavit philosophica, quæ ad nostram quoque ætatem pervenerunt. Hic autem observandum est, Romanos didicisse tantum philosophiam Græcorum, sed parum vel nihil eidem addidisse. Sic Cicero lingva latina varia argumenta philosophica pertractavit, ita tamen, ut partim Academicos, partim Stoicos, & in paucis Aristotelicos sequeretur duces, eorumque dogmata, pro insigni qua polluit eloquentiæ facultate illustraret. Idem de Seneca adfirmandum, qui Stoicis potissimum subtilitatibus delectabatur, ut alios prætereamus. Quod vero Romani in philosophando intra metas ab aliis positas, ita substiterint, ejus rei caussa non absurde repeti potest ab ipsa imperii magnitudine & cum ejus administratione conjuncta multitudine negotio-

=== p018_pdf010_L ===
[REDAKTION: Tryckt s. 12. negotio- + rum = negotiorum.]
rum. Viris practicis non plus temporis concedebatur philosophiæ impendendum, quam quod publicis negotiis suffurabantur. Et qui vivaciori erant ingenio, ad Rempublicam accedere voluerunt. Hinc plures eloquentiæ se consecrarunt, quam alam ad rempublicam esse credebant. Maxime quoque impediebatur Philosophiæ cursus & incrementa, tam bellis externis, quam potissimum motibus internis, quibus vasta illa imperii moles identidem conqvassabatur. Quod autem reliqvum fuit literarum & Philosophiæ lumen, id gentium barbararum incursiones cum ipso tandem imperio oppresserunt.

§. VII.
Exponendum quoque est, quæ sub Papismo fata subierit libertas philosophandi. Qvibus ex seminibus conceptus sit Papismus, quibus augmentis creverit, & qvomodo demum ad maturitatem pervenerit, viri eruditissimi ac perspicacissimi dudum explicuerunt. Id autem extra controversiam positum est, illum conflatum esse ex ineptiis, figmentis & fraudibus innumeris; qui omnis apparatus id sibi propositum habuit, ut Papa, & qui ipsi

=== p019_pdf010_R ===
[REDAKTION: Tryckt s. 13.]
addicti erant, in conscientias primum, & mox in bona hominum, existimationem & vitam absolutum dominium exercerent, imo ipsa orbis imperia & eorum jura invaderent sibique subjicerent. Quum vero facile intelligerent mortalium callidissimi, huic instituto nihil magis esse contrarium libertate philosophandi, non postrema erat cura, hanc partim opprimere, partim ita flectere ac moderari, ut rebus inde suis nihil existeret periculi. Scholæ quidem in Papismo erant, in quibus prima duntaxat literarum & religionis rudimenta tradebantur. Qvi vero in hisce docebant clerici erant, adeoque arctissimo subjectionis vinculo Papæ obstricti. Hi discipulis instillabant principia servitutis, quorsum imprimis pertinet doctrina de eminentia & potestate Papæ, & obsequio illi, ut Vicario DEI sine exceptione præstando. Nec multo melior erat conditio Academiarum. Et hæ saltem qua maximam partem auctoritate Pontificis institutæ sunt, atque supremæ ejus inspectioni subjacebant omnes. Episcopi erant Cancellarii vel Rectores perpetui. Ex ordine clericorum eligebantur Professores. Qvis hoc rerum statu

=== p020_pdf011_L ===
[REDAKTION: Tryckt s. 14.]
auderet libere philosophari? Nec desunt rerum testimonia. Virgilius Episcopus Salisburgensis a Bonifacio Archiepiscopo Moguntino publica censura castigatus est, quod statueret dari antipodes. Sunt, qui illum hanc ob culpam a Papa Zacharia munere privatum referant. [NOT H-N03] Id saltem indubium est, eundem Pontificem misisse legatos, qui hac de re quam diligentissime cognoscerent, additis mandatis ut si convictus fuisset reus, sacerdotii honore exutus Ecclesia pelleretur. Tanti discriminis erat Mathesin colere & Astronomiam. Nec periculi expers fuit scientia naturalis reliqua. Qvi enim in ea aliquantum supra vulgum sapiebant, his objiciebatur crimen magiæ, ut exempla Alberti Magni & Cornelii Agrippæ docent. Quid? quod ipse Papa Sylvester II. quum studio philosophico impensius operaretur Magiæ suspicionem non evitaverit. Politicam vel attingere vix ausus est quisquam. Hanc enim considerabant ut sapientiam quandam diabolicam, cui filii tantum hujus seculi studerent, & quæ veræ sapientiæ ac prudentiæ e diametro opposita esset. [NOT H-N04] Ratio ejusmodi proscriptionis est

[ORIGINALNOT H-N03 | tryckt *] Conf. Baile. titulo Virgile.
[ORIGINALNOT H-N04 | tryckt **] Conf. Gundlingii hist. Liter: Cap. IV. Sectio II. §. LXXXI.

=== p021_pdf011_R ===
[REDAKTION: Tryckt s. 15.]
in promtu. Veræ namque politicæ palmarium est munus, Principum & imperii civilis jura adstruere, quæ ut proculcarentur exigebat ratio status Monarchiæ Papisticæ; quare altum de illis voluit esse silentium. Nec tamen ab omni Philosophia media hæc ætas abhorruit. Exstabant nimirum Scholastici, qvibus Aristotelica potissimum placita arridebant. Hi autem scripta Aristotelis non habebant, atque si habuissent, non intellexissent, utpote lingvæ Græcanicæ ignari, verum versionibus utebantur latinis, & quidem deductis ex alia versione nempe arabica, de qua quid sentiendum sit, vel inde judicari potest, quia interpretes Arabes, lingvam græcam vix recte intelligebant, [NOT H-N05] & qui ex Arabica in latinam Aristotelem transmitterent, vix Arabum sensum ubique adsequebantur. Quin itaqve loco veri Aristotelis monstrum quoddam vel spectrum ejus potius prodierit, nullum superest dubium. Interim umbra quædam libertatis philosophicæ apud Scholasticos mansit, quum de notionibus atque ideis acri-

[ORIGINALNOT H-N05 | tryckt *] Confr. Salmasius in Præfat: ad tabul Cebet; [OSÄKER H-N05-TITEL: förkortad boktitel "ad tabul Cebet;" återges som i trycket utan tyst upplösning.]

=== p022_pdf012_L ===
[REDAKTION: Tryckt s. 16. acri- + ter = acriter.]
ter inter se digladiarentur. Primaria litis materia erat quæstio: an in solo intellectu residerent universalia, an vero præterea in re ipsa agnoscerent fundamentum. Qvi priorem tuebantur opinionem Nominales, posterioris assertores Reales dicebantur. Neque hoc, qvidquid erat libertatis illis invidebat regnum papisticum. Ad ejus enim interesse spectabat, quod homines in speculationibus vanis atque sterilibus ingenio abuterentur, adeoque sic avocarentur ab investiganda vera ac genuina rerum divinarum & humanarum scientia, qua nihil esset aptius detegendo mysterio iniquitatis. Res planior erit, ubi seorsim in considerationem venerint variæ portiones doctrinæ scholasticæ, ejusque in illis indoles ac genius. In Logica sibi triumphare videbantur, quam instrumentum instrumentorum, artem artium & solem orbis rationalis appellabant, verum tantum abest, ut de veritate invenienda & apta methodo disponenda aliquid solidi docuerint, ut potius hanc doctrinam inanibus tricis & sterilibus quæstionculis corruperint perverterintque & in artem quandam nugatoriam transformaverint. Methaphysicam [REDAKTION: trycket har Methaphysicam med handskrivet streck över första h]

=== p023_pdf012_R ===
[REDAKTION: Tryckt s. 17, arksignatur C.]
scientiarum reginam salutabant, sed qvam pariter tot entitatum, hæcceitatum aliarumque inutilium abstractionum panniculis induebant, ut nonnisi in regno tenebrarum regiam dignitatem tueri potuerit. Theologia naturalis ex principiis metaphysicis tantum, & illis qvidem, ut modo innuimus corruptis, tradebatur, non vero ab experientia & contemplatione mundi, qvæ una est vera ejus tradendæ ratio; qvare non potuit non fontis impuri retinere saporem. De Pneumatologia reliqva & Psychologia idem dictum esto. Philosophia deniqve moralis Scholasticorum variis qvoqve vitiis erat infecta & præsertim qvidem hisce: I. Neglexit considerationem naturæ humanæ, qva tamen in ista doctrina nihil magis est necessarium. Nam ut omnia officia naturæ humanæ convenire debent, ita qvæ circa illa versantur præcepta, accuratiorem ejus notitiam fundamenti instar præsupponunt. II. Metaphysicas speculationes intrusit, qvæ cum in omni philosophia parum, in hac disciplina minimum adferunt utilitatis. III. Quæstiones spinosas & ineptas magno numero concumulavit. IV. Certa non se-

=== p024_pdf013_L ===
[REDAKTION: Tryckt s. 18. se- + qvebatur = seqvebatur.]
qvebatur principia, sed modo a ratione, modo a Scriptura, modo a Pontificum decretis argumenta depromsit. V. Dubitationem & incertitudinem fovit, adeoqve viam pandit scepticismo morali, imo probalismo [REDAKTION: trycket har probalismo för probabilismo] Jesuitico, qvo vitæ ac moribus nulla capitalior pestis existere potuit. Qvod autem magnus ille Grotius e sterqvilinio Scholasticorum aliqvantulum auri eruerit, id vasto ejus ingenio est tribuendum. Leibnitius qvoq; de Scholasticis mitiorem sententiam dixit. De cetero commune dudum orbis eruditi judicium exstitit, eos parum vel nihil ad promovenda philosophiæ augmenta contulisse.

§. VIII.
Deducit nos ratio ordinis ad considerandum, qvomodo libertas philosophandi restituta & in orbem Europæum postliminio fuerit reducta. Viam tantæ mutationi singularis qvædam fatorum conspiratio aperuit. Constantinopoli a Turcis occupata, viri qvidam doctissimi salutis caussa interiora Europæ loca petiverunt. Hi lingvæ græcæ notitiam, barbarie temporum intermortuam & propemodum exstinctam resuscitarunt; adeoqve id effecerunt, ut ab impu-

=== p025_pdf013_R ===
[REDAKTION: Tryckt s. 19, arksignatur C 2. impu- + ris = impuris.]
ris rivulis ad ipsos veteris eruditionis fontes homines revocarentur. Exules isti magnam bonorum librorum suppellectilem secum attulerunt, aliisque faventiori mercurio usis, exstiterunt auctores, ut sumtus præberent, quibus hi thesauri, a Turcis auri non doctrinæ avidis redimerentur. Et quod mireris, multi eorum præter græcam, latinam quoque lingvam callebant, quare admodum erant idonei ad monumenta græcanica in hanc transferenda, quod & re ipsa præstiterunt; ceu de Trapezuntio, Bessarione, Gaza, Argyropylo, aliisque constat. Renascituræ philosophiæ obstetricias quoque manus præbuit liberalis Principum & Magnatum favor. Perennis hæc est gloria Alphonsi Neapolis & Arragoniæ, Ludovici XI. Galliæ, Mathiæ Corvini Hungariæ, Regum, ut & Mediceorum Cosmorumque, Principum Florentinorum, aliorumque. Accessit incomparabile Typographiæ inventum, quo factum est, ut ingeniorum fetus, qui ante non nisi tarde & multo cum labore ac sumtu propagabantur manu scribarum, jam facili negotio & leviori impensa in infinitam multitudinem excreverint.

=== p026_pdf014_L ===
[REDAKTION: Tryckt s. 20.]
His ita præparatis, reformatio religionis, ardentissimis multorum votis dudum exoptata, tandem advenit, cum lumine divino humanum juxta orbi restituens. Erat Lutherus barbariei & præsertim philosophiæ scholasticæ infensissimus & irreconciliabilis osor, cujus Plautino sale perfricandæ nullam intermisit occasionem. Nec leve momentum ad literas & philosophiam revocandam præstitit acutum juxta ac modestum Melanchthonis ingenium, & multiplex ac profunda eruditio. Ad hoc suam quoque contulit symbolam Erasmus, & illam haud spernendam, licet professione externa sacris purioribus non esset addictus. Quid multis? ubi in exilium ejiciebatur papismus, impedimenta philosophiæ ab eodem enata, simul removebantur; & qui antea metu Papæ ne hiscere quidem ausi fuerant, jam suam de rebus divinis & humanis libere proferebant sententiam. Æqvis autem passibus procedebant lingvarum & philosophiæ studia, quod in illa præsertim ætate admodum fuit necessarium. Nam antequam ulterius provehi posset philosophia, prius indagandum erat, quid olim [OSÄKER H-VIII-01: bläckfläck på p026_pdf014_L täcker delvis "im" i olim; synliga staplar och sammanhang stödjer olim.] in orbe lucis fuerit. Id autem ut

=== p027_pdf014_R ===
[REDAKTION: Tryckt s. 21.]
succederet negotium, e re erat, monumenta veterum undique conquirerentur, a mendis purgarentur, & omnia adhiberentur subsidia, quæ ad illa intelligenda aliquid possent conferre. Recte igitur, & quidem ex singulari providentia divina factum est, quod maxima quælibet ingenia studio lingvarum, Criticæ & Philologiæ se consecraverint, adeoque veterum sapientia reclusa, ad acquirenda nova scientiarum augmenta viam paraverint. Multis etjam post reformationem placuit philosophia Aristotelica, sed quam non e vitiosis versionibus, ut Scholastici sed ex Aristotele ipso didicerunt. Et si dicendum quod res est, ad tempora usque Cartesii maxima Aristotelis auctoritas mansit. Nec tamen deerant, qui aliis quoque Philosophis pretium statuerent. Sic philosophiam Stoicam excoluit Lipsius, Epicuream Gassendus; & Plato, ut olim, ita hac etjam ætate suos habuit admiratores. Progressu vero temporis non satis esse ducebant philosophiam veterum intelligere & explicare; sed novis quoque excogitandis & studium & operam accommodarunt. Nimis vero prolixum foret recensere omnes,

=== p028_pdf015_L ===
[REDAKTION: Tryckt s. 22.]
qui hoc & superiori seculo vel novas veritates invenerant, vel saltem invenisse sibi sunt visi, quod vastum quoddam historiæ opus absolveret. Nostro instituto suffecerit, nonnullos tantum adduxisse, qui vel meritis vel fama prævaluerunt.

Cæteros inter primum sibi locum jure quam optimo vendicat Illustris Baco de Werulamio; qui ingenio instructus erat subtili juxta ac solido & vere architectonico, quod non solum omnes ad scientias eadem vi propendebat, sed ad Rempublicam literariam instituendam ac dirigendam ipsa providentia destinatum videbatur. Admirationem auget, quod vir a primis adolescentiæ annis ad senectutem usque negotiis gerendis intentus, tantum profuit scientiis, quantum nemo unus eorum, quorum per integrum vitæ spatium, hoc unicum fuit negotium. Hic veterum defectus ingenue detexit, quod in unaquaque scientia desiderabatur, aperuit, & modum docuit, quo scientiæ & novis incrementis ditarentur, & generi humano redderentur proficuæ. Consilio ejus debentur societates scientiarum in Anglia, Gallia, Germania & alibi institutæ. Nec dubitamus, quin

=== p029_pdf015_R ===
[REDAKTION: Tryckt s. 23. Kustoden nedtill på sidan lyder "mi-", vilket avviker från nästa sidas "itaque" (sannolikt sättarfel i kustoden; meningen "Quum itaque eandem adhibeat..." är grammatiskt sammanhängande).]
plurima eorum, quæ post Verulamium sunt inventa, aliquo saltem modo illi accepta ferenda sint. Et plura inveniri potuissent, si consilia ab hoc Mentore data, posteri pressius fuissent secuti; prout certo certius nobis persvademus, restare adhuc multa, in lucem & commodum societatis humanæ, suo tempore proditura, ubi viæ ab eo monstratæ sequens, si quæ futura est, institerit ætas.

Renatus Cartesius, ingenium natura acutum artium mathematicarum cultura egregie expolivit. Quum vero inter eruditos, & præsertim in Academiis, maximam opinionum multitudinem ac varietatem observasset, omnem istam scientiam habuit dubiam & incertam, sibique proposuit nihil admittere, nisi quod ipse clare ac distincte perciperet, quod unicum statuit scientiæ omnis principum [REDAKTION: trycket har principum för principium]. Sic novum peperit philosophiæ systema. Sed quantocunque conatu certitudinem consectabatur, in multis tamen ingenio indulsit, adeoque in veterum incidit errorem, quo, experientia relicta, loco genuinæ veritatis hypotheses protulit. Ut alia prætermittam, κοσμογονία ejus est figmentum, ut ipse concedit, Quum

=== p030_pdf016_L ===
[REDAKTION: Tryckt s. 24.]
itaque eandem adhibeat ad explicanda phœnomena naturæ, quid de rationibus ex ejusmodi principio enatis, statuendum sit, quilibet facile intelligit. Nec tamen censendus est, nihil omnino præstitisse. Primum enim philosophiæ scholasticæ, cujus adhuc magna erat auctoritas, gravissimum & propemodum lethale inflixit vulnus. Nec parum ad hoc effecit, ut mathesis ad scientiam naturalem studio majori applicaretur. Et quamvis in pneumaticis ipsum punctum veri non semper attigerit, multa tamen tradidit, quæ suum adhuc pretium retinent & retinebunt semper. Ad libere denique philosophandum singulare exemplum præbuit & incitamentum.

Thomas Hobbes Anglus, Cartesio coævus, libertate philosophandi non utebatur solum, sed etiam abutebatur. In methaphysicis [REDAKTION: trycket har methaphysicis med handskrivet streck över första h], physicis, moralibus & politicis nova procudit dogmata, sed quæ maximam partem impia sunt & monstrosa. Ut ex pluribus unum adferram, horrendum utique erat, quod jus ac fas & honestum omne, imo ipsam religionem ab arbitrio imperii civilis suspenderet. Hoc tamen inter merita illius potissimum

=== p031_pdf016_R ===
[REDAKTION: Tryckt s. 25, arksignatur D.]
habetur, quod ingenium humanum penitissime perscrutatus fuerit, adeoque occasionem præbuerit aliis inveniendi, quæ sine illo non reperissent, quod de se ipso fatetur Pufendorfius.

In hæc tempora incidit ætas Hugonis Grotii, qui profundum ingenium & vastam suam eruditionem ad explicandum Jus naturæ adhibuit. Ut primus erat, qui hanc scientiam ex professo tractavit, ita tantum in ea præstitit, ut vix alius ei æquiparari possit. Sive enim extensionem ipsam tractationis ad plurimos casus, sive argumentorum soliditatem, sive fœcunditatem propositionum, sive exemplorum varietatem & copiam, quin reliquis palmam præripuerit, dubium est nullum. Rectius vero fecisset vir magnus, si a particularibus quibusdam religionis Christianæ scitis abstinuisset, quibus attactis, tot Theologorum censuras in se provocavit.

Samuel Pufendorfius Juri Naturali excolendo se inprimis adplicuit. Doctrinas autem Grotianas partim adoptavit, partim quoque immutavit, quædam occasionem suppeditante Hobbesio invenit, nec pauca ex proprio inge-

=== p032_pdf017_L ===
[REDAKTION: Tryckt s. 26. inge- + nii = ingenii.]
nii fundo protulit, adeoque scientiam hanc in formam justi systematis redegit. Variæ vero & quidem acerbissimæ querelæ, quas partim Theologi, partim Jurisconsulti quidam contra eum moverunt, vel ab inepto provenerunt Zelo, vel inde quod Pufendorffium ejusque dogmata parum intelligerent.

Si quis unquam libertatem philosophandi exercuit, certe is erat Christianus Thomasius, cui proprius fundus Jurisprudentiæ nimis arctus videbatur; quare ad omnes philosophiæ partes exspatiatus est, ubique novatorem agens. In metaphysicis, pneumaticis & anthropologicis paradoxa tradit, imo ridicula & absurda. In doctrina morali ad subtilitates nimias, & ab indole istius disciplinæ abhorrentes delabitur. In jure naturali non male docuit, quamdiu vestigia Pufendorffii pressit; sed ubi illis rejectis adhibet propria, in transversum abripitur. Et quis tulerit, quod legem naturæ nullam esse dicat, in locum ejus consilium tantum substituens? Principia justi, honesti & decori, quibus destinata sunt nodis solvendis non sufficiunt. In Jurisprudentia Ecclesiastica cornicum oculos figere sibi videtur,

=== p033_pdf017_R ===
[REDAKTION: Tryckt s. 27, arksignatur D 2.]
ita tamen ut Principibus ubique aduletur, & in illos omnia jura Ecclesiæ transscribat. Id vero recte & cordate ab eo factum, quod persecutiones religionis caussa omnes, nulla non occasione dissvadeat. De cetero varia passim apud illum obveniunt, quæ alibi frustra quæsiveris, & ubi recte fuerint applicata, suo non carebunt usu. Inprimis id habet cum Hobbesio commune, quod in detegendis vitiis humanis admodum sit oculatus.

Gothofr. Wilhelmus Leibnitius vir stupendi ingenii, ad omnes artes ac scientias æque aptus, Mathematicus erat, Physicus, Metaphysicus, Historicus, Politicus, Jurisconsultus, imo Theologus; & cum viris, in singulis harum scientiarum versatissimis, frequens literarum commercium exercuit. In mathesi & metaphysica præsertim excelluit. Mathesin invento calculi integralis & differentialis auxit. In metaphysicis etiam novas hypotheses excogitavit, quorsum inprimis pertinet systema Harmoniæ præstabilitæ, cui doctrina de monadibus, nexu rerum & alia id genus subserviunt. Nodum de origene [REDAKTION: trycket har origene för origine] mali per mundum suum optimum sol-

=== p034_pdf018_L ===
[REDAKTION: Tryckt s. 28. sol- + vere = solvere.]
vere voluit. Præterea circa singulas fere scientias aliquid consilii dedit, qualia in actis Lipsiensibus occurrunt non pauca; maluit quippe sua in alienis quam propriis hortis crescere.

Christianus Wolfius doctrinas Leibnitianas partim integras, partim aliquantum immutatas suo systemati inseruit. Nec pauca ab aliis Philosophis præsertim Aristotelicis desumsit. Sic Aristotelem in eo sequitur, quod ab Ontologia exorsus, notiones istas abstractas in omnes disciplinas ingerit. Et vix ostendi potest dogma, quod Wolfii sit proprium. Id autem illi est peculiare, quod methodum Mathematicis familiarem, & inde mathematicam dictam, rigide magis, quam alius aliqvis ante eum, ad philosophiam applicuerit. Hac tamen methodo nemo sibi illudi patiatur, quasi omnia, quæ illa traduntur, ad certitudinem mathematicam sint evecta. Quæ apud Wolfium omnino inveniuntur hypotheses, ista licet methodo indutæ, hypotheses esse non desinunt. Observandum quoque est, eundem certaminibus cum Theologis, & quod illa comitabatur, tristi suo fato edoctum, in operibus deinde latinis hypotheses ab illis, quæ sub

=== p035_pdf018_R ===
[REDAKTION: Tryckt s. 29.]
demonstrationem cadunt, veritatibus, aliquando separasse; quamvis id semper non fecerit. Ut paucis me explicem, qui hypothetica sejungere, & scholastica spernere didicit, non solum sine periculo, sed etiam cum fructu Wolfium legere poterit.

Ex multis illis, qui de scientia naturali bene meruerunt, Duumviros istos celebratissimos Robertum Boylium & Jsaacum Newtonum nominabimus. Quod Boylium attinet, quam connatam habuit ingenii sagacitatem, hanc pertinaci cum labore, nec sine magnis sumtibus exercuit in arcanis naturæ per experimenta explorandis. Quantum vero præstiterit, varia ejus, quæ exstant opera, satis declarant. Merita vero ejus extollit cum solida eruditione sociata pietas non fucata; quippe quum naturam scrutaretur non solum ut homines nova luce perfunderet, vel commoda societatis humanæ augeret, sed etiam ut ex consideratione rerum variarum in mundo cognitionem Ipsius Creatoris erueret, & impietatem profligaret. Atque, ut post fata quoque salubre adeo institutum promoveret, salarium honorificum constituit

=== p036_pdf019_S ===
[REDAKTION: Tryckt s. 30; slut på del I (Pars prior).]
viro docto, qui prælectionibus publicis ex contemplatione naturæ attributa divina illustraret. Inter alios quibus hæc tradita est sparta, locum quoque obtinuit Wilhelmus Derrhamus, cujus opere præstantissimo Physico-Theologico pari cum fructu & voluptate fruimur.

Jsaacus Newton communi orbis eruditi judicio tantum fuit ingenium, quantum vix singulis seculis nascitur. Inventa methodo fluxionum, quæ eodem recidit, atque calculus integralis & differentialis Leibnitii, eo successu mathesin ad scientiam naturalem applicuit, quo ante eum nemo, nec post illum adhuc alius, quod vel ex Theoria motuum cœlestium patet. Præterea, quibus augmentis creverit mathesis & scientia naturalis acta societatum, scientiis perficiendis dicatarum, inprimis docent. Ex hisce, autem speciminis loco allatis, liquere arbitramur, quantum libertas philosophandi faciat ad promovenda scientiarum incrementa.

SOLI DEO GLORIA.
