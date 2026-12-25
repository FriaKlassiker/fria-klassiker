# Fria Klassiker: kvalitetsgranskning av dual-OCR och översättningsunderlag

## Hassel / Dahlgren, *De libertate philosophandi, pars prior* (1744)

**Version:** 0.1 · **Datum:** 21 december 2026  
**Work-ID:** `05_Hassel_1744_De_libertate_philosophandi_I`  
**Bedömt material:** 36 delade faksimilsidor (`pages_split/*.jpg`), `catalog_meta.json`, `ppocrv6` och `catmus` sidtranskriptioner, `ppocrv6_normalized.txt`, `ppocrv6_diplomatic.txt` samt `disagreement_report.json`/`.md`.  
**Status:** preliminär AI-baserad kvalitetsgranskning med fullständig bildkontroll av samtliga 36 sidor (inklusive 6 detaljbeskärningar). Inte en färdig kritisk utgåva eller mänskligt slutkollationerad referenstranskription.

## 1. Samlad bedömning

**De råa OCR-transkriptionerna (`PP-OCRv6` och `CATMuS`) duger inte direkt som översättningsunderlag, men faksimilbilderna är genomgående mycket tydliga och har möjliggjort en komplett bildkontrollerad arbetsbas för samtliga 36 sidor.** Den nu framtagna arbetsbasen (`05_Hassel_1744_De_libertate_philosophandi_I_arbetsbas_v0.1.txt`) är redo som indata för en första svensk arbetsöversättning i Gemma 27B, förutsatt att den följer arbetsbasens rättade sidordning och termbank.

Fyra typer av fel i råunderlaget hade annars skadat översättningen allvarligt:

1. **Felbundna blad i skanningen (s. 2–3 och s. 4–5):** I den skannade boken är blad A2 (tryckt s. 2–3 = `p010_pdf006_L`–`p011_pdf006_R`) och blad A3 (tryckt s. 4–5 = `p008_pdf005_L`–`p009_pdf005_R`) omkastade. En översättning i rå skanningsordning skulle bryta `§ I` mitt i ett ord (`fal-` → `Hæc`), kasta läsaren in i slutet av `§ III` och `§ IV`, och först därefter hoppa tillbaka till `§ II` och `§ III`.
2. **Uppslagsövergripande dedikation och tappade namn:** På `p001` tappar PP-OCRv6 hela huvudtiteln (`LIBERTATE PHILOSOPHANDI`) och förvanskar preses namn (`HENRICI HASSEL`). På `p002` tappar båda systemen huvudmottagaren biskop `ERICO ALSTRIN`. På `p004`–`p005` löper den översta dedikationen till domprosten `D. OLAVO OSANDRO` horisontellt över uppslaget, vilket fick båda OCR-systemen att klyva hans namn och ämbetstitlar vertikalt i obegripliga fragment.
3. **Tre grekiska facktermer utelämnade eller förvanskade av båda systemen:** `πολύσημος` (§ I, s. [1]), `πατροπαραδότου` (§ IV, s. 6) och `κοσμογονία` (§ VIII, s. 23) föll bort eller ersattes med nonsens i både PP-OCRv6 och CATMuS. Samtliga tre har verifierats via detaljbeskärning.
4. **Meningsändrande OCR-fel i brödtexten:** Både negationer (`non esset addictus`, `non solum`, `non desinunt`), centrala begrepp (`sensum` → `senium`, `reperissent` → `perissent`, `osor` → `olor`, `fetus` → `ferus`, `viæ` → `vix`) och radomkastningar (`ratio stamunus`, `bepoterit.`) förekommer i råfilerna.

**Kontrollens gräns:** Samtliga 36 sidbilder har granskats visuellt av AI och sex svårare regioner (tre grekiska ord, bläckfläck på s. 20, fraktur-ortnamn på s. [4], slutet av s. 29) har kontrollerats med högupplösta beskärningar. Någon oberoende mänsklig slutkollation eller jämförelse med ett annat tryckt exemplar har inte utförts. Kvarvarande osäkerheter är öppet markerade i arbetsbasen och sammanfattade i avsnitt 5.

## 2. Vad som har kontrollerats

Samtliga filer i det bifogade paketet har granskats:

- `catalog_meta.json`: katalogmetadata har verifierats mot titelbladet (`p001_pdf001_S`).
- `pages_split/*.jpg`: samtliga 36 delade sidbilder (`p001_pdf001_S`–`p036_pdf019_S`), utan undantag, har inspekterats visuellt. Sex utvalda partier har dessutom beskärts och kontrollerats i full upplösning.
- `dual_ocr/ppocrv6/*.txt` och `dual_ocr/catmus/*.txt`: samtliga 36 sidpar har jämförts programmatiskt ord för ord (inte bara de 200 första oenigheterna i `disagreement_report.json`, som avbryts vid `p014_pdf008_L` trots att det totala antalet rapporterade oenigheter är 620).
- `ppocrv6_normalized.txt` och `disagreement_report.json`/`.md`: kontrollerade mot bilderna och mot vår egen fullständiga 36-sidorsjämförelse.

### Bildstruktur, datering och verifiering mot titelbladet

Titelbladet (`p001_pdf001_S`) bekräftar katalogpostens grunduppgifter men ger viktiga preciseringar:

- **Titel:** *Disputatio academica, de libertate philosophandi, cujus partem priorem ...*
- **Preses:** `HENRICI HASSEL, Eloqvent. Profess. Reg. & Ord.` (Henrik Hassel, professor i vältalighet vid Kungliga akademien i Åbo).
- **Respondent:** `S:æ R:æ M:tis ALUMNUS JONAS G. DAHLGREN Smolandus` (katalogposten anger endast *Jonas Dahlgren*). Titelbladet ensamt avgör inte hur det intellektuella författarskapet fördelar sig mellan preses och respondent.
- **Disputationsdatum:** `D. XIV. Aprilis Anni MDCCXLIV.` (**14 april 1744**).
- **Tryckort och tryckare:** `ABOÆ, Excud. Joh. Kiæmpe, R. Acad. Typogr.`
- **Arkivpåskrifter:** I övre högermarginalen finns handskrivet `"4."` och svagt `"66"`, vilka utelämnas ur den tryckta källtexten.

| Faksimil-ID | Tryckt sida / signatur | Innehåll | Notering |
|---|---|---|---|
| `p001_pdf001_S` | Titelblad | Titel, preses, respondent, datum, tryckare | PP tappar huvudtiteln och förvanskar preses namn. |
| `p002_pdf002_L`–`p003_pdf002_R` | Onumrerade | Dedikation I till biskop Ericus Alstrin i Växjö | Båda OCR tappar `ERICO ALSTRIN`; originaltryckfel `obseravntiæ`, `extitatus`. |
| `p004_pdf003_L`–`p006_pdf004_L` | Onumrerade | Dedikation II till 6 adressater (Osander, Fleege, Växjö lektorer, Colljander, Stocke, Grönqvist) | Dedikationen till Olavus Osander löper över uppslaget `p004`–`p005`; svenska sockennamn i fraktur. |
| `p007_pdf004_R` | s. [1], `A` | § I börjar (definition av *libertas philosophandi*) | Grekiskt ord `πολύσημος` tappat av båda OCR. |
| `p010_pdf006_L` | s. 2 | § I slut, § II börjar (*servitus*) | **Felbunden i skanningen** (kommer efter `p008`–`p009`). |
| `p011_pdf006_R` | s. 3, `A 2.` | § II slut, § III börjar (frihetens nödvändighet) | **Felbunden i skanningen**; kustod `Hæc` knyter an till s. 4 (`p008`). |
| `p008_pdf005_L` | s. 4 | § III slut, § IV börjar (orientalerna) | **Felbunden i skanningen** (placerad före `p010`–`p011`). |
| `p009_pdf005_R` | s. 5 | § IV forts. (grekernas resor, egyptierna) | Kustod `ris` knyter an till s. 6 (`p012`). |
| `p012_pdf007_L` | s. 6 | § IV forts. (egyptierna, kaldéerna, perserna) | Grekiskt ord `πατροπαραδότου` (Stanley) förvanskat av båda OCR. |
| `p013_pdf007_R`–`p016_pdf009_L` | s. 7–10 (`B` på s. 9) | § IV slut, § V (grekerna, Sokrates), § VI börjar (romarna) | Originalnot H-N01 (s. 9) och H-N02 (s. 10, `Plutrach.`). |
| `p017_pdf009_R`–`p018_pdf010_L` | s. 11–12 (`B 2` på s. 11) | § VI slut (kejsartiden, Cicero, Seneca), § VII börjar (papismen) | Inga blanka sidor; skanningssegmentet löper obrutet över s. 10–12 (`negotio-` / `rum.`). |
| `p019_pdf010_R`–`p024_pdf013_L` | s. 13–18 (`C` på s. 17) | § VII (påvemakten, Virgilius, skolastiken, nominalister/realister, moralfilosofi I–V), § VIII börjar | Originalnoter H-N03, H-N04 (s. 14) och H-N05 (s. 15). |
| `p025_pdf013_R`–`p036_pdf019_S` | s. 19–30 (`C 2`, `D`, `D 2`) | § VIII (Konstantinopel, boktryckarkonsten, reformationen, Bacon, Descartes, Hobbes, Grotius, Pufendorf, Thomasius, Leibniz, Wolff, Boyle, Newton) | Bläckfläck på s. 20 (`olim`); grekiskt ord `κοσμογονία` och kustodavvikelse `mi-` på s. 23; slutformel `SOLI DEO GLORIA.` på s. 30. |

## 3. Bedömning av varje steg

| Steg | Bedömning | Underlag och betydelse |
|---|---|---|
| Bildunderlag (`pages_split`) | Mycket gott | Alla 36 sidor är skarpa och läsliga; inga blanka baksidor. Enda fysiska skadorna är en mindre bläckfläck på s. 20 (`olim`) och enstaka slitna typer (t.ex. `PASTORI` på `p005`). |
| Sidordning i skanningen | Kritiskt bindningsfel | Blad A2 (s. 2–3) och blad A3 (s. 4–5) är omkastade i originalbandet/skanningen. Måste korrigeras före översättning. |
| PP-OCRv6 | Användbar som bas för brödtext men otillräcklig ensam | Bevarar 533 långa `ſ`, men missar anfangsbokstäver, huvudtiteln (`p001`), stora versaler (`ERICO ALSTRIN`), grekiska ord och kastar om rader på tre sidor (`p003`, `p021`, `p035`). |
| CATMuS | Värdefull som oenighetsindikator | Normaliserar `ſ → s` (0 långa `ſ`) och räddar flera ord där PP fallerar (t.ex. `sensu`, `potestate`, `falso`, `viæ`, `didicit`), men inför egna allvarliga fel (`tuo`, `addidi`, `olor`, `perissent`, `libertis`, `nout`) och misslyckas på fraktur-ortnamn. |
| Oenighetsrapport (`disagreement_report.json`) | Bra varningssignal men trunkerad | Rapporterar totalt 620 ord-oenigheter (4,16 % tecken / 20,1 % ord), men JSON-listan innehåller bara de 200 första posterna (`p001`–`p014`). Vår egen körning över samtliga 36 sidor hittade 28 sidor med >= 2,5 % teckenskillnad. |
| Läsordning och noter | Korrigerade i arbetsbasen | Alla 5 originalnoter (`*` och `**` på s. 9, 10, 14, 15) har avgränsats med unika ID (`H-N01`–`H-N05`), kustoder och arksignaturer har avlägsnats och den uppslagsövergripande dedikationen har sammanfogats. |

## 4. Dokumenterade läsbeslut med bildbelägg

Samtliga 50 dokumenterade läsbeslut lagras strukturerat i `05_Hassel_1744_De_libertate_philosophandi_I_lasbeslut_v0.1.json`. Nedan redovisas de viktigaste bildkontrollerade besluten där rå-OCR annars hade förvrängt filosofin, logiken eller historiska fakta.

| Sida (tryckt s.) | PP-OCRv6 | CATMuS | Bildkontrollerad läsning | Betydelse för innebörden |
|---|---|---|---|---|
| `p001_pdf001_S` (titel) | *[tappad titel]* / `A NRICT HAS` | *[tappad titel]* / `IA Q NRICI FITAS JEC` | `LIBERTATE PHILOSOPHANDI,` / `HENRICI HASSEL,` | Återställer verkets huvudtitel och preses namn. |
| `p002_pdf002_L` (ded. I) | `AE` | `TE2 E 21 14—` | `Dn. ERICO ALSTRIN,` | Identifierar dedikationens mottagare (biskopen i Växjö). |
| `p004`–`p005` (ded. II) | `D. OLAVO` ... `Wen` / `OSANDRO` | `D. OLANO` ... `Vu` / `OSANDRO` | `D. OLAVO OSANDRO, ... Wexionensis Diœceseos Archi-PRÆPOSITO` | Sammanfogar den uppslagsövergripande dedikationen till domprosten i Växjö. |
| `p004_pdf003_L` (ded. II) | `Hitis/ Dragsfàrd Wäſtanftärd` | `Ditis! Orugenit, Mastanfidrb` | `Hitis, Dragsfiärd & Wästanfiärd` | Verifierat via detaljbeskärning: sockennamnen på Kimitoön i fraktur. |
| `p007_pdf004_R` (s. [1], § I) | `facultatis πλ́ est` | `facultatis est` | `facultatis πολύσημος est` | Verifierat via detaljbeskärning: visar att *facultas* är mångtydigt och definieras normativt, inte fysiskt. |
| `p012_pdf007_L` (s. 6, § IV) | `rraditionis ππdοs` | `traditionis παιεςπαενdοrς` | `traditionis πατροπαραδότου` | Verifierat via detaljbeskärning: Stanleys grekiska term för fäderneärvd tradition hos kaldéerna. |
| `p014_pdf008_L` (s. 8, § V) | `fuo ingenio` | `tuo ingenio` | `suo ingenio` | Hindrar att Platon sägs lägga till något ”av *ditt* geni” i stället för ”av *sitt eget* geni”. |
| `p015_pdf008_R` (s. 9, § V) | `licet fallo reus` | `licet falso reus` | `licet falso reus` | Hindrar att ”fastän falskeligen anklagad” (om Sokrates) blir ”jag bedrar”. |
| `p019_pdf010_R` (s. 13, § VII) | `addicti erant` | `addidi erant` | `addicti erant` | Hindrar att påvens anhängare (*qui ipsi addicti erant*) förvanskas till verbet ”jag lade till”. |
| `p021_pdf011_R` (s. 15, § VII) | `ratio stamunus,` / `Arabum senium` | `ratio stæ¬` / `Arabum sentum` | `palmarium est munus ... ratio status` / `Arabum sensum` | Rättar både radomkastning och det allvarliga felet att översättarna knappt begrep arabernas ”ålderdom” (*senium*) i stället för deras ”mening/innebörd” (*sensum*). |
| `p025_pdf013_R` (s. 19, § VIII) | `ingeniorum ferus` | `ingeniorum fetus` | `ingeniorum fetus` | Hindrar att ”snillets alster” (böcker) blir ”vilddjur” (*ferus*). |
| `p026_pdf014_L` (s. 20, § VIII) | `osor` / `nom esset addictus` | `olor` / `nous esset addictus` | `osor` / `non esset addictus` | Räddar den kritiska negationen om att Erasmus yttre bekännelse *inte* hörde till den renade läran, och hindrar att Luther kallas ”svan” (*olor*) i stället för skolastikens ”hatare” (*osor*). |
| `p028_pdf015_L` (s. 22, § VIII) | `non folum` / `quia` | `pe, tolum` / `qva` | `non solum` / `quin` | Räddar den bärande konstruktionen `non solum ... sed` om Francis Bacon och `Nec dubitamus, quin`. |
| `p029_pdf015_R` (s. 23, § VIII) | `vix ab co monstratx` / `κοονια ea jus` | `viæ ab eo monstratæ` / `c¬ tus` | `viæ ab eo monstratæ` / `κοσμογονία ejus` | Rättar ”knappast” (*vix*) till ”den väg” (*viæ*) som Bacon visat, och återställer grekiska `κοσμογονία` om Descartes kosmogoni. |
| `p031_pdf016_R` (s. 25, § VIII) | `non reperiſſent` | `non perissent` | `non reperissent` | Kritisk betydelsevändning: CATMuS ”skulle inte ha gått under” (*perissent*) i stället för ”skulle inte ha funnit” (*reperissent*) om Hobbes impulser till Pufendorf. |
| `p034_pdf018_L` (s. 28, § VIII) | `hypotheses esse non desinunt` | `hypotheses esse nout desinunt` | `hypotheses esse non desinunt` | Bekräftar den centrala negationen i kritiken mot Christian Wolff: hypoteser upphör *inte* att vara hypoteser genom matematisk framställningsform. |
| `p035_pdf018_R` (s. 29, § VIII) | `didici` / `bepoterit.` / `premoveres` | `didicit` / `poterit.` / `premoreres` | `didicit` / `poterit.` / `promoveret` | Rättar personbytet (*didici* → *didicit*), radomkastningen (*bepoterit.*) och verbformen *promoveret* (verifierad via detaljbeskärning) om Robert Boyles testamenterade föreläsningar. |

### Konkreta exempel där OCR-fel annars hade ändrat filosofin eller logiken

1. **Definitionen av *libertas philosophandi* (§ I, s. [1]):** Utan det grekiska ordet `πολύσημος` försvinner författarens semantiska motivering till varför *facultas* i definitionen måste avgränsas som rättmätig befogenhet (*licite & sine justa reprehensione*) i motsats till den fysiska eller psykologiska förmågan (*potestas*) att rikta uppmärksamheten — en distinktion som bär upp hela § I:s tes att sanningen i sig inte lyder under människans vilja, men att rätten att yttra sitt omdöme gör det.
2. **Kritiken av Descartes och Wolff (§ VIII, s. 23 och 28–29):** Bortfallet av `κοσμογονία` (s. 23) hade gjort satsen om Descartes erkända fiktion meningslös, och förvanskningen av `non desinunt` (s. 28) eller `didici` (s. 29) hade skadat Hassel/Dahlgrens noga avvägda slutsats om att Wolffs matematiska metod inte förvandlar hypoteser till matematiskt bevisade sanningar, men att den som lärt sig skilja hypotetiskt från skolastiskt ändå kan läsa Wolff med behållning.
3. **Pufendorfs förhållande till Hobbes (§ VIII, s. 25):** CATMuS-läsningen `non perissent` i stället för `non reperissent` hade förvandlat ett erkännande av Hobbes psykologiska skarpblick (som gav andra anledning att upptäcka sådant de annars inte funnit) till ett påstående om att andra utan honom hade gått under.

## 5. Kvarvarande `[OLÄST]`/`[OSÄKER]`-frågor och rekommendation inför Gemma-översättning

Inga ställen i verket är helt `[OLÄST]`. Fyra avgränsade frågor kvarstår öppet markerade för slutgranskning:

1. **`H-VIII-01` (`p026_pdf014_L`, s. 20):** En rund bläckfläck täcker delvis bokstäverna `im` i `olim` (`quid olim in orbe lucis fuerit`). Synliga staplar och sammanhang stödjer `olim` starkt, men läsningen är markerad som `[OSÄKER H-VIII-01]` för kontroll mot annat exemplar.
2. **`H-N05-TITEL` (`p021_pdf011_R`, s. 15):** Originalnoten ger den förkortade hänvisningen `Confr. Salmasius in Præfat: ad tabul Cebet;`. Den återges bokstavstroget i arbetsbasen utan tyst bibliografisk upplösning (avser sannolikt *Tabula Cebetis*).
3. **`H-KUSTOD-23` (`p029_pdf015_R`, s. 23):** Kustoden nedtill lyder `mi-`, medan nästa sida (`p030_pdf016_L`, s. 24) börjar med `itaque` (`Quum itaque eandem adhibeat...`). Meningen är syntaktiskt och innehållsligt obruten; avvikelsen bedöms som sättarfel i kustoden men bör noteras vid kollation.
4. **`H-ORIG-TYPOS` (flera sidor):** Originaltryckets egna sättarfel (`obseravntiæ`, `extitatus`, `vertutis`, `trediderunt`, `trasmigrarent`, `Plutrach.`, `Methaphysicam`/`methaphysicis` med samtida handskrivet streck över första `h`, `probalismo`, `principum`, `origene`) har bevarats i arbetsbasen med redaktionella noter i stället för att tyst emenderas.

**Rekommendation:** Gå direkt vidare till svensk arbetsöversättning i Gemma 27B utifrån `05_Hassel_1744_De_libertate_philosophandi_I_Gemma_underlag_v0.1.md`. Översättningen ska strikt följa arbetsbasens rättade sidordning (s. [1], 2, 3, 4, 5, 6–30), bevara alla sid-ID:n och alla fem originalnoter (`H-N01`–`H-N05`), samt använda den verkspecifika termbanken (31 termer).
