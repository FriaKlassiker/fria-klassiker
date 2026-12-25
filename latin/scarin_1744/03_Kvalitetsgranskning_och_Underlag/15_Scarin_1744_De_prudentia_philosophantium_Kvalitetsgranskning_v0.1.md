# Fria Klassiker: kvalitetsgranskning av dual-OCR och preliminär arbetsbas

## Algot Scarin / Johan Frosterus, *Meletema philosophicum de prudentia philosophantium* (1744)

**Version:** 0.1 · **Datum:** 21 december 2026  
**Bedömt material:** 17 delade faksimilsidor (`pages_split/*.jpg`), dual-OCR-utdata (`PP-OCRv6` och `CATMuS`), oenighetsrapport (`disagreement_report.json` / `.md`) samt katalogmetadata (`catalog_meta.json`).  
**Status:** resultatgranskning och bildkontrollerad preliminär arbetsbas för översättning. Ingen färdig diplomatisk eller textkritisk utgåva; ingen oberoende mänsklig slutkollation eller jämförelse med andra exemplar har gjorts.

## 1. Samlad bedömning

**De råa OCR-utdragen kan inte gå direkt till översättning, men den nya, bildkontrollerade arbetsbasen (`arbetsbas_v0.1.txt`) är redo som granskningsbart underlag för Gemma 27B.** Dual-OCR-körningen håller överlag betydligt högre teknisk nivå än äldre enkel-OCR-körningar (1,79 % normaliserad teckenskillnad och 10,29 % ordskillnad mellan `PP-OCRv6` och `CATMuS` över 17 sidor), men oenigheterna och de gemensamma blinda fläckarna träffar exakt de ställen som styr argumentationen: avhandlingens titel, tre grekiska nyckelställen, paragrafnumrering, pronomen och centrala kunskapsteoretiska verb.

Den viktigaste metodiska lärdomen från detta verk är att **enighet mellan två OCR-system inte är bevis för korrekthet**. På `p014_pdf008_L` (§ IX) läser *både* `PP-OCRv6` och `CATMuS` ordet `sectarium` (tryckt med långt s och `ct`-ligatur: `ſectarium`) som `lectarium`. Ordet flaggades därför inte i `disagreement_report.json`, trots att det bär paragrafens huvudtes: filosofen måste pröva andras meningar *om han inte vill uppträda som sekterist*. Endast visuell kontroll av samtliga 17 sidor fångade felet.

Samtidigt är bildunderlaget skarpt och välbevarat. Samtliga 17 sidor har kunnat läsas visuellt, och sju särskilt känsliga områden (titelbladets handskrivna datum, tre grekiska passager, `sectarium` i § IX, rubriken till § XI samt sista uppslagets paginering) har verifierats i högupplösta delförstoringar. Fyra äkta redaktionella osäkerheter kvarstår öppet markerade i arbetsbasen (`S-P01-01`, `S-P06-01`, `S-P16-01`, `S-P17-01`).

## 2. Vad som har kontrollerats

Samtliga filer i paketet `15_Scarin_1744_De_prudentia_philosophantium.tar.gz` har granskats:

- `catalog_meta.json`: katalogmetadata, sidomfång och anmärkning om sista uppslagets paginering.
- `pages_split/p001_pdf001_S.jpg`–`p017_pdf009_R.jpg`: **samtliga 17 delade sidbilder har inspekterats visuellt** (17 av 17), med kompletterande delförstoringar av sju detaljregioner.
- `02_transcript/dual_ocr/ppocrv6/*.txt` och `catmus/*.txt`: sidvis jämförelse av båda OCR-motorerna.
- `02_transcript/disagreement_report.json` och `.md`: samtliga 182 flaggade ord-oenigheter har genomgåtts och lösts mot faksimilet.
- `02_transcript/ppocrv6_normalized.txt` och `ppocrv6_diplomatic.txt`: kontrollerade mot bilderna för tappade anfanger, radordning, kustoder och paragrafnummer.

**Kontrollens gräns:** granskningen är en preliminär AI-stödd faksimilkontroll över ett enda digitaliserat exemplar (Filosofia.fi / `scarin1744_83.pdf`). Någon kollation mot andra bevarade tryckexemplar har inte gjorts, vilket särskilt berör sista uppslagets paginering (`14` / `17`) och det handskrivna disputationsdatumet på titelbladet.

### Bildstruktur och datering

| Sid-ID | Tryckt sida | Innehåll | Kontrollnivå |
| --- | --- | --- | --- |
| `p001_pdf001_S` | Onumrerad | Titelblad. | Full visuell kontroll + delförstoring av datumraden. |
| `p002_pdf002_L` | Onumrerad | Blank baksida till titelbladet (endast spegelvänt genomslag). | Full visuell kontroll. |
| `p003_pdf002_R` | [1] (ark `A`) | Toppvinjett, § I (*Ostenditur necessitas prudentiæ philosophantium*), början. | Full visuell kontroll. |
| `p004_pdf003_L` | 2 | Slut på § I; hela § II (*De necessaria intellectus emendatione*). | Full visuell kontroll. |
| `p005_pdf003_R` | 3 (ark `A2`) | § III (*De necessaria Voluntatis emendatione*), början; grekiskt `φιλαυτίᾳ`. | Full visuell kontroll + delförstoring av grekiska. |
| `p006_pdf004_L` | 4 | Slut på § III (Paulus-citat på grekiska, Seneca-citat); början av § IV. | Full visuell kontroll + delförstoring av grekiska och `anxiæ`. |
| `p007_pdf004_R` | 5 | Fortsättning av § IV (*Eandem ulterius commendat*). | Full visuell kontroll. |
| `p008_pdf005_L` | 6 | Slut på § IV; början av § V (*De adminiculis studii Philosophici*). | Full visuell kontroll. |
| `p009_pdf005_R` | 7 | Fortsättning av § V (lärda sällskap, brevväxling, samtal). | Full visuell kontroll. |
| `p010_pdf006_L` | 8 | Slut på § V (matematik, kemi, historia); början av § VI. | Full visuell kontroll. |
| `p011_pdf006_R` | 9 (ark `B`) | Fortsättning av § VI (erfarenhet, förnuft/uppenbarelse, grekiskt `ἐν ὑπακοῇ τῆς πίστεως`). | Full visuell kontroll + delförstoring av grekiska. |
| `p012_pdf007_L` | 10 | Slut på § VI (`ars sit longa...`); början av § VII (*a posteriori*). | Full visuell kontroll. |
| `p013_pdf007_R` | 11 (ark `B2`) | Slut på § VII (`vitium subreptionis`, Baumeister); början av § VIII (*a priori*). | Full visuell kontroll. |
| `p014_pdf008_L` | 12 | Slut på § VIII; början av § IX (*De prudentia in dijudicanda veritate*, `sectarium`). | Full visuell kontroll + delförstoring av § IX och `sectarium`. |
| `p015_pdf008_R` | 13 | Slut på § IX (Cicero *De nat. deor.* 2); början av § X (*in communicanda veritate*). | Full visuell kontroll. |
| `p016_pdf009_L` | 14 | Slut på § X (`pædantismus demonstrandi`, `stylus mathematicus`); början av § XI. | Full visuell kontroll + delförstoring av § XI-rubriken. |
| `p017_pdf009_R` | 17 [för 15?] | Slut på § XI (`non scholæ sed inprimis vitæ`) samt slutvinjett. | Full visuell kontroll + delförstoring av sidtal och rad 1. |

**Verifiering av titelblad och datering (`p001_pdf001_S`):**
Trycket anger `MELETEMA PHILOSOPHICUM De PRUDENTIA PHILOSOPHANTIUM`, framlagt vid Kungliga akademien i Åbo (*in Reg. academ. Aboënsi*) under presidium av **Algot A. Scarin** (*Hist. & phil. civ. prof. reg. & ord.*) av **Johannes Frosterus** (*Stipendiarius Regius*, *Ostro-Botn.*) *Pro GRADU*. Tryckort och tryckare är `ABOÆ, Excud. Joh. Kiæmpe, R. A. Typ.` Årtalet är tryckt `Anno MDCCXLIV.` (1744) och månaden `Decembr.`. Mellan `die` och `Decembr.` lämnades ett tryckt tomrum där någon **för hand** har skrivit in **`19`**. Handskriften återfinns i delförstoringen men får inte presenteras som tryckt uppgift utan reservation (`S-P01-01`). Fördelningen av det intellektuella författarskapet mellan preses och respondent kan inte avgöras enbart utifrån titelbladet.

## 3. Bedömning av varje steg

| Steg | Bedömning | Underlag och betydelse |
| --- | --- | --- |
| Bildunderlag (`pages_split`) | Mycket gott | Samtliga 17 sidor är skarpa, väl beskurna och fullt läsbara. Enstaka sidnummer i övre ytterkant (`p004`, `p011`, `p013`, `p014`) är lätt slitna eller suddiga, men brödtexten är genomgående tydlig. |
| `PP-OCRv6` | God grund men otillräcklig ensam | Missar systematiskt stora anfanger (`Vam`, `Vi`, `Nteqvam`, `N`, `Ncumbit`, `Vemadmodum`, `DEstat`), misstolkar titelbladets versaler (`RUDEN`, `JUM`), tappar eller förvanskar all grekiska, läser fel på avgörande ord (`deferuerint`, `tuam`, `qui`, `ers sis`, `lectarium`) och kastar om radföljden nederst på `p009`. Bevarar däremot 289 långt `ſ` i diplomatisk form. |
| `CATMuS` | Värdefullt komplement men opålitligt ensamt | Löser flera `PP-OCRv6`-fel (t.ex. `deseruerint`, `suam`, `cui`, `ars sit`, `hominum`, anfanger), men har hög frekvens av `s/f/l`-förväxlingar (`folidam`, `laepe`, `fanitatem`, `lcholae`) och semantiskt skadliga läsningar (`ingenti` för `ingenii`, `carum` för `earum`, `tuas` för `suas`, `contundunt` för `confundunt`, `serendum` för `ferendum`). Missar liksom `PP-OCRv6` grekiskan och `sectarium`. |
| Oenighetsrapport (`disagreement_report`) | Mycket användbar triagering, ej heltäckande | De 182 flaggade ord-oenigheterna styr effektivt uppmärksamheten mot titelbladet (4,99 % teckendiff), `p012` (3,19 %), `p003` (2,87 %) och `p015` (2,55 %). Fångar dock inte gemensamma fel där båda motorerna är eniga (framför allt `lectarium` för `sectarium` på `p014`). |
| Läsordning, struktur och noter | Enkel och enhetlig efter rättelse | Avhandlingen löper sammanhängande genom §§ I–XI utan tryckta fotnoter; samtliga källhänvisningar (Paulus, Seneca, Joh. 3:33 & 7:17, Baumeister, Cicero) står i brödtexten. Arksignaturer (`A`, `A2`, `B`, `B2`), kustoder och ornamentet på `p003` har rensats ur arbetsbasen. Radordningsfelet på `p009` (`porrigunt.`) har rättats. |

## 4. Dokumenterade läsbeslut med bildbelägg

Nedan redovisas de viktigaste av de 44 bildkontrollerade läsbesluten (fullständig maskinläsbar förteckning finns i `15_Scarin_1744_De_prudentia_philosophantium_lasbeslut_v0.1.json`).

### 4.1 Exempel där OCR-fel annars hade ändrat filosofin eller logiken

1. **Anti-sekterism blir obegriplig genom dual-OCR-enighet (`p014_pdf008_L`, § IX):**  
   Både `PP-OCRv6` och `CATMuS` läser `Incumbit philosopho, nisi lectarium agere velit`. Delförstoringen visar tydligt **`sectarium`** (`ſectarium` med `ct`-ligatur). Tesen är att filosofen är skyldig att pröva andras uppfattningar innan han antar dem, *om han inte vill uppträda som sekterist/skolbunden eftersägare*. Ett fel som inte ens syns i oenighetsrapporten hade här slagit ut inledningen till § IX.

2. **”Överge” erfarenheten blir ”överlämna” (`p011_pdf006_R`, § VI):**  
   `PP-OCRv6` läser `experientiam unicam basin & fundamentum cognitionis philosophicæ deferuerint`, medan `CATMuS` och faksimilet har **`deseruerint`** (`de-ſeruerint`). Att *överge* erfarenheten som enda grundval är avhandlingens centrala metodkritik mot ogrundad apriorism; `deferuerint` vänder verbets innebörd.

3. **Tre grekiska nyckelställen försvinner i båda OCR-körningarna (`p005`, `p006`, `p011`):**  
   - På `p005_pdf003_R` (§ III) blir **`φιλαυτίᾳ`** (*egenkärlek*, i dativ) till `qιλαυnα` (`PP`) och `quavria` (`CATMuS`).  
   - På `p006_pdf004_L` (§ III) stympas Paulus-citatet ur Rom 1:22 (**`Φάσκοντες εἶναι σοφοὶ, ἐμωράνθησαν.`** — *då de utgav sig för att vara visa blev de dårar*) till `ὲαι,εω ράνθσαν.` (`PP`) respektive `οασκαντις ἐμαι πφεὶ, εμω-` (`CATMuS`).  
   - På `p011_pdf006_R` (§ VI) försvinner den bärande distinktionen om uppenbarade sanningar — att övertygelsen inte vinns genom spekulation utan **`ἐν ὑπακοῇ τῆς πίστεως`** (*i trons lydnad*, med hänvisning till Joh. 3:33 och 7:17) — i `sed cυπως` (`PP`) respektive `led έκ υπακοὶ πις πιστως` (`CATMuS`).

4. **Pronomen- och kasusbyten ändrar vem som talar och vem som drabbas (`p008`, `p015`, `p017`):**  
   - På `p017_pdf009_R` (§ XI) läser `PP-OCRv6` `doctrinam tuam` (*din lära*), medan `CATMuS` och faksimilet har **`doctrinam suam`** (*sin egen lära*: filosofer får inte befläcka sin egen lära genom motsägelsefulla handlingar).  
   - På `p015_pdf008_R` (§ X) läser `PP-OCRv6` `rationem perionæ qui veritatem communicat`, medan `CATMuS` och faksimilet har dativ **`personæ, cui`** (*hänsyn till den person till vilken han förmedlar sanningen*). Med nominativ `qui` byter relativsatsen syftning från mottagare till förmedlare.  
   - På `p008_pdf005_L` (§ IV) ändrar `CATMuS` `meditationes suas` till `tuas`; på `p003_pdf002_R` (§ I) ändrar `PP-OCRv6` `ingenii sui vires` till `fui`.

5. **Sentens och verb förvanskas i centrala metodavsnitt (`p012`, `p014`, `p015`):**  
   På `p012_pdf007_L` (§ VI) förvandlar `PP-OCRv6` den hippokratiska grundsatsen **`cum ars sit longa, vita brevis`** till `cum ers sis longa`. På `p014_pdf008_L` (§ IX) ändrar `CATMuS` `res magis confundunt qvam illustrant` (*rör ihop snarare än klargör*) till `contundunt` (*krossar*), och på `p015_pdf008_R` blir `judicium est ferendum` (*fälla omdöme*) till `serendum` (*så*).

### 4.2 Översikt över centrala lösta läsbeslut

| Sid-ID | PP-OCRv6 | CATMuS | Fastställd läsning (faksimil) | Betydelse för tolkningen |
| --- | --- | --- | --- | --- |
| `p001_pdf001_S` | `RUDEN / PHILOSOPHA / JUM` | `RUDEL / PHILOSOPHA / UN` | `PRUDENTIA PHILOSOPHANTIUM` | Återställer avhandlingens titel. |
| `p001_pdf001_S` | `submittis` | `subuittit` | `submittit` | Rätt verbperson (3 pers. sg.). |
| `p001_pdf001_S` | `die Decembr.` | `die9 Decembr.` | `die [handskrift: 19] Decembr.` | Skiljer handskrivet datum från tryck. |
| `p003_pdf002_R` | `prudentia philo. sophantium` | `prudentiae philosophantium` | `prudentiæ philosophantium` | Återställer genitiv i § I-rubriken. |
| `p003_pdf002_R` | `ingenii fui vires` | `ingenii sui vires` | `ingenii sui vires` | Reflexivt pronomen, inte verbform. |
| `p004_pdf003_L` | `ingenii` | `ingenti` | `ingenii` | *Öva förståndet*, inte *väldig*. |
| `p004_pdf003_L` | `derivatæ ... earum` | `deriuata ... carum` | `derivatæ ... earum` | Plural kongruens med *Regulæ*. |
| `p005_pdf003_R` | `§. II.` | `§. III.` | `§. III.` | Undviker dubbelnumrerad § II. |
| `p005_pdf003_R` | `qιλαυnα` | `quavria` | `φιλαυτίᾳ` | Återställer *egenkärlek* i affektlistan. |
| `p006_pdf004_L` | `ὲαι,εω ράνθσαν.` | `οασκαντις ἐμαι πφεὶ, εμω-` | `Φάσκοντες εἶναι σοφοὶ, ἐμωράνθησαν.` | Återställer Paulus-citat (Rom 1:22). |
| `p008_pdf005_L` | `uium ... DOrro` | `usum ... torro` | `usum ... Porro` | Nyttokriterium och början på § V. |
| `p009_pdf005_R` | `kommum` (+ omkastat `porrigunt.`) | `hominum` | `hominum` (rätt radföljd) | Korrekt meningsgräns och innebörd. |
| `p011_pdf006_R` | `deferuerint` | `deseruerint` | `deseruerint` | *Överge* erfarenheten som grundval. |
| `p011_pdf006_R` | `sed cυπως Joh. 3: 33` | `led έκ υπακοὶ πις πιστως loh. 3: 33t` | `sed ἐν ὑπακοῇ τῆς πίστεως Joh. 3: 33 7: 17.` | Uppenbarelsens kunskapsväg (*i trons lydnad*). |
| `p012_pdf007_L` | `ers sis longa` | `ars sit longa` | `ars sit longa` | Återställer klassisk sentens. |
| `p014_pdf008_L` | `X / lectarium` | `§. IX. / lectarium` | `§. IX. / sectarium` | Rätt paragrafnummer och central anti-sekterismtes. |
| `p014_pdf008_L` | `confundunt` | `contundunt` | `confundunt` | *Förvirra/sammanblanda*, inte *krossa*. |
| `p015_pdf008_R` | `de Nae. Deor.` | `de Nat. Deor.` | `de Nat. Deor.` | Korrekt Cicero-hänvisning. |
| `p015_pdf008_R` | `infervire ... perionæ qui` | `inseruire ... pertonæ cui` | `inservire ... personæ, cui` | *Tjäna* och rätt dativsyftning (*till vilken*). |
| `p016_pdf009_L` | `obrineri ... XI. / DEstat` | `obtineri ... §. XI. / Restat` | `obtineri ... §. XI. / Restat` | Återställer sluttes i § X och början av § XI. |
| `p017_pdf009_R` | `doctrinam tuam ... confervat` | `doctrinam suam ... conservat` | `doctrinam suam ... conservat` | *Sin egen lära* och *bevarar hälsan*. |

## 5. Kvarvarande osäkerheter och rekommendation inför Gemma-översättning

Fyra redaktionellt avgränsade osäkerheter kvarstår i `arbetsbas_v0.1.txt` och får inte suddas bort i tysthet under översättningen:

1. **`S-P01-01` (`p001_pdf001_S`):** Disputationsdagen `19` i `die [19] Decembr. Anno MDCCXLIV.` är tillskriven för hand i ett tryckt tomrum. Återge med källmarkering och utan att utge dagen för tryckt uppgift.
2. **`S-P06-01` (`p006_pdf004_L`):** Ordet `anxiæ` är tryckt med `æ`-ligatur i `veritatum ab aliis anxiæ qvæsitarum`, där adverbformen `anxie` sannolikt avses. Behåll tryckformen i arbetsbasen och kommentera kort vid översättning.
3. **`S-P16-01` (`p016_pdf009_L`):** Rubriken till § XI är tryckt `De prudentia phitosophantium, quodad mores.` (tydligt tryckfel `t` för `l` samt sammanskrivet `quodad`). Behåll markeringen i basen men översätt utifrån den uppenbart avsedda betydelsen.
4. **`S-P17-01` (`p017_pdf009_R`):** Sista uppslaget är tryckt numrerat `14` (`p016`) och `17` (`p017`). Kustoden `do-` på s. 14 och fortsättningen `doctrinam suam contrariis factis contaminare...` överst på s. `17` binder ihop meningen direkt utan textbortfall och följs av slutvinjetten. Detta talar starkt för ren felpaginering av s. 15, men en slutlig bibliografisk kontroll bör jämföra ett annat exemplar.

**Rekommendation:** Kör Gemma 27B direkt mot `15_Scarin_1744_De_prudentia_philosophantium_Gemma_underlag_v0.1.md` (inte mot råa OCR-filer). Eftergranska särskilt återgivningen av de tre grekiska ställena, `vitium subreptionis` (§ VII), den wolffianska distinktionen `cognitio historica` / `cognitio philosophica` (§ V), `sectarium` (§ IX) samt spänningen mellan affekternas skadliga dominans (§ III) och ofruktbar kunskap `sine affectu` (§ IV).
