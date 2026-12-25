# Fria Klassiker: kvalitetsgranskning av dual-OCR och källunderlag

## Browallius / Holmudd, *De nexu inter virtutes intellectuales & morales* (1745)

**Version:** 0.1 · **Datum:** 21 december 2026  
**Bedömt material:** samtliga 24 delade sidbilder (`pages_split/p001_pdf001_S.jpg`–`p024_pdf013_S.jpg`), dual-OCR från PP-OCRv6 och CATMuS, normaliserad/diplomatisk PP-OCRv6-text samt `disagreement_report.json`/`.md`.  
**Status:** bildkontrollerad källgranskning och preliminär arbetsbas för översättning. Ingen slutgranskad kritisk eller diplomatisk utgåva; ingen ny Gemma-översättning har producerats i detta steg.

## 1. Samlad bedömning

**De råa OCR-utdragen kan inte skickas direkt till översättning, men den nya bildkontrollerade arbetsbasen (`v0.1`) är nu tillräckligt ren och verifierad för en första svensk arbetsöversättning i Gemma.** Samtliga 24 delade sidbilder i `14_Browallius_1745_De_virtutibus` har kontrollerats visuellt, och de flaggade oenigheterna mellan PP-OCRv6 och CATMuS har avgjorts mot faksimilet.

Bildmaterialet är ovanligt skarpt och lättläst genom hela trycket. Den höga uppmätta oenigheten mellan motorerna (7,01 % teckenskillnad och 26,94 % ordskillnad i `disagreement_report.json`) beror främst på fyra återkommande faktorer: (1) fem paratextsidor i svensk fraktur (`p004`–`p006`, `p023`–`p024`) där CATMuS bryter samman kraftigt; (2) den latinska dedikationen över uppslaget `p002`–`p003` där löptexten är satt radvis över mittvecket och klyvs av båda motorerna; (3) stora anfanger, långt `ſ` (336 förekomster i PP-OCRv6) och typografiska ligaturer; samt (4) två korta grekiska inslag (`p016`, `p021`) som båda OCR-motorerna förvanskar.

**Viktigast ur filosofisk synvinkel är att flera till synes små enstaka teckenfel i PP-OCRv6 annars hade förvanskat bärande begrepp eller vänt satsernas innebörd:** `nexum` blev `vexum` (`p015`), `conferat` ("bidrar med") blev `conterat` ("krossar", `p017`), `sensum perfectionis` blev `lenium`/`lentum perfectionis` (`p009`), `Posuit` ("satte/instiftade") blev `Poluit` (`p021`), `officio suo` ("sin egen uppgift") blev `officio tuo` (`p020`), `nævo` ("fläck/brist") blev `navo` (`p019`), och det finita verbet `sint.` tappades helt på `p009`. Efter faksimilkontrollen är dessa lösta, och fem genuina tryckfel/namnformer i originalet kvarstår öppet markerade med `[OSÄKER: ...]`.

## 2. Vad som har kontrollerats

Samtliga filer i det levererade arkivet har ingått:

- `catalog_meta.json`: katalogmetadata (preses, respondent, år, institution, titel, källa).
- `pages_split/p001_pdf001_S.jpg`–`p024_pdf013_S.jpg`: samtliga **24 delade sidbilder**, visuellt kontrollerade sida för sida. Tre partier med liten stil, grekiska ligaturer eller svag svärtning (`p004`, `p016`, `p021`) har dessutom granskats i högupplösta beskärningar.
- `02_transcript/dual_ocr/ppocrv6/*.txt` och `catmus/*.txt`: fullständig parvis jämförelse.
- `02_transcript/disagreement_report.json` & `.md`, `ppocrv6_normalized.txt` & `ppocrv6_diplomatic.txt`.

**Kontrollens gräns:** Alla 24 sidor har fått full visuell kontroll mot faksimilet för titel, namn, paratexter, filosofisk huvudtext, negationer, citat och avslutning. Arbetsbasen är likväl en preliminär AI-granskad lästext, inte en mänskligt kollationerad kritisk utgåva, och ingen jämförelse med andra bevarade exemplar av trycket har utförts.

### Bildstruktur och datering

Titelbladet (`p001_pdf001_S`) verifierar katalogpostens uppgifter:

- **Titel:** *Dissertatio philosophica de nexu inter virtutes intellectuales & morales*
- **Preses:** Johan Browallius (*Dn. Johanne Browallio, S. S. Theol. Doct. ac Scient. Nat. Prof. Reg. & ord. h. t. Rect. Magnif.*)
- **Respondent:** Gabriel G. Holmudd, *Ostrobotniensis*
- **Institution och datum:** Kungliga akademien i Åbo (*in Regia Academia Aboënsi*), **4 juli 1745** (*Die IV. Julii Anni MDCCXLV.*)
- **Tryckare:** Johan Kiämpe (*ABOÆ, Excud. JOH. KIÆMPE, Reg. Ac. Typ.*)

Överst i högra marginalen på titelbladet finns den handskrivna siffran `41.` (och `42` syns på följande bladkant i samlingsbandet), vilket inte hör till trycktexten.

| Sid-ID | Tryckt sida | Språk / typsnitt | Innehåll |
| --- | --- | --- | --- |
| `p001_pdf001_S` | Onumr. | Latin (antikva/kursiv/fraktur) | Titelblad. |
| `p002_pdf002_L`–`p003_pdf002_R` | Onumr. | Latin | Latinsk dedikation till åtta gynnare och lärare i Wasa och Åbo. Löptexten nedtill löper radvis över uppslaget. |
| `p004_pdf003_L` | Onumr. | Svenska (fraktur) | Dedikation till handelsmannen Jobst Niclas Schultz i Åbo, undertecknad Gabriel G. Holmudd. |
| `p005_pdf003_R` | Onumr. | Svenska (fraktur) | Dedikation till handelsmannen Israel Hanson samt fem råd- och handelsmän i Wasa, undertecknad Gabriel G. Holmudd. |
| `p006_pdf004_L` | Onumr. | Svenska (fraktur) | Gratulationsdikt (*Fägnsamt Skalde Qwäde*) av Isr. Biörk. |
| `p007_pdf004_R`–`p014_pdf008_L` | s. [1]–8 | Latin | Avhandlingens huvudtext, **Cap. I, §§ I–V**. |
| `p014_pdf008_L`–`p021_pdf011_R` | s. 8–15 | Latin + grekiska (`p016`, `p021`) | Avhandlingens huvudtext, **Cap. II, §§ I–IV**, avslutad med `Θεῷ Μόνῳ δόξα.` |
| `p022_pdf012_L` | Onumr. | Franska (kursiv/antikva) | Gratulationsskrivelse av Israel Æimelæus (*Ostrobotn. de nation.*). |
| `p023_pdf012_R`–`p024_pdf013_S` | Onumr. | Svenska (fraktur) | Gratulationsskrivelse av Jobst Niclas Schultz Junior. |

Inga blanka baksidor eller skadade/saknade blad förekommer i de 24 sidbilderna. Avhandlingen har inga separata fotnoter; samtliga auktoritetshänvisningar (Wolff, Thümmig, Aristoteles, Cicero, Diogenes Laertius, Wendelin, Liebenthal, Golius, Plutarchos, Wanochius, Baumeister, Augustinus) står insprängda i brödtexten.

## 3. Bedömning av varje steg

| Steg | Bedömning | Underlag och betydelse |
| --- | --- | --- |
| Bildunderlag | Mycket gott | Samtliga 24 sidor är skarpa, väl beskurna och fullt läsbara. Enstaka svagt infärgade bokstäver (`p004`) och 1700-talsligaturer i grekiskan (`p016`) har kunnat lösas med beskärning. |
| PP-OCRv6 | Bra grund på latin och fraktur, men riskfyllda enstaka fel | Klarar svensk fraktur betydligt bättre än CATMuS, men tappar stora anfanger (`E`, `P`, `D`, `J`, `H`, `I`, `S`, `N`, `L`), missar halva titeln, läser långt `ſ` som `l`/`t`/`f` (`lenium`, `Poluit`, `conterat`) och förstör grekiskan. |
| CATMuS | God komplementläsning på latinsk brödtext, underkänd på fraktur | Räddar flera viktiga latinska ord där PP-OCRv6 fallerar (`nexum`, `conferat`, `officio suo`, `Posuit`, `ÆIMELÆUS`), men har 52–79 % ordskillnad på svensk fraktur (`p004`–`p006`, `p023`–`p024`) och klarar inte grekiska. |
| Oenighetsmönster | Högt diagnostiskt värde men inte uttömmande | `disagreement_report.json` fångar flertalet fel, men på vissa ställen missar båda modellerna samma fenomen (anfanger, grekiska ligaturer, delad uppslagsrad på `p002`–`p003`, samt `lenium`/`lentum` för `sensum` på `p009`). |
| Läsordning och noter | Avgörande korrigering på `p002`–`p003` | Uppslagsdedikationen på `p002`–`p003` måste läsas radvis över mittvecket. Kustoder (`ur-`, `ita`, `§. III.`, `§. IV.`, `igi-`, `an-`, `THU-`, `tera`, `tat`, `tra-`, `qui-`, `tum`, `huic`, `lun-`, `Skall`) och arksignaturer (`A`, `A2`, `B`, `B2`) måste avlägsnas. |

## 4. Dokumenterade läsbeslut med bildbelägg

Fullständig maskinläsbar förteckning över samtliga 29 lösta oenighetsposter finns i `14_Browallius_1745_De_virtutibus_lasbeslut_v0.1.json`. Tabellen nedan sammanfattar de viktigaste bildkontrollerade besluten.

| Sid-ID | PP-OCRv6 | CATMuS | Fastställd läsning | Betydelse för text och filosofi |
| --- | --- | --- | --- | --- |
| `p001_pdf001_S` | `De A inter IES INTELLECI ALESMORALES` | `De NEXU inter VIRTUTES INTELLECTUALES MORALES` | `De NEXU INTER VIRTUTES INTELLECTUALES & MORALES,` | Återställer avhandlingens fullständiga titel. |
| `p002`–`p003` | Kluvna halvmeningar; `Gnoscite`, `conferrare`, `OCMUDD` | Kluvna halvmeningar; `foroscite`, `confecrare`, `tcemnon` | `Ignoscite … levidense, Vobis consecrare sustinuerim … mihimet gratulor … HOLMUDD.` | Återställer läsordningen över uppslaget och samtliga åtta adressaters titlar. |
| `p004_pdf003_L` | `goda à ska`, `CDCR ynnest`, `drémmalm` | `goda alska`, `EDER`, `dremma om` | `goda älska`, `EDER ynnest`, `drömma om.` | Räddar centrala ord i den svenska dedikationen till Jobst Niclas Schultz. |
| `p006_pdf004_L` | `odödliga siät`, `lärdoms krannare`, `ISR. BIORK` | `sial`, `kiannare`, `33658` | `odödliga siäl`, `lärdoms kiännare`, `ISR. BIÖRK.` | Säkerställer mening och författarnamn i gratulationsdikten. |
| `p008_pdf005_L` | `bas prohibet`, `Erfectio`, `conicia` | `has prohibet`, `ierfectio`, `conscia` | `has prohibet`, `Perfectio`, `conscia` | Bevarar kontrasten `illas` / `has` samt Wolffs definition av fullkomlighet och självmedvetande. |
| `p009_pdf005_R` | `lenium perfectionis … lecum fert` | `lentum perfectionis … secum fert` | `sensum perfectionis … secum fert` | Avgörande: förnimmelsen/känslan av fullkomlighet (`sensum`), inte "långsam" (`lentum`). |
| `p009_pdf005_R` | `concessa ז.` | `concessa fint as ili` | `concessa sint.` | Återställer satsens finita verb som PP tappade helt. |
| `p011_pdf006_R` | `woffus`, `babitus adquifici` | `Wolffius`, `habitus adquisiti` | `Wolffius`, `habitus adquisiti` | Säkerställer källhänvisningen och definitionen av dygder som förvärvade färdigheter. |
| `p015_pdf008_R` | `Per vexum aliud non intelligimus`, `UNtellectus` | `Per nexum …`, `Intellectus` | `Per nexum aliud non intelligimus`, `Intellectus` | Räddar avhandlingens nyckeldefinition av begreppet `nexus`. |
| `p016_pdf009_L` | `πς ηι πράρισς αγαθοι όρεγεται.` | `[korrupt grekiska]` | `πᾶσα γνῶσις καὶ προαίρεσις ἀγαθοῦ τινος ὀρέγεται.` | Återställer hela Aristotelescitatet (*EN* I.4, 1095a14–15). |
| `p017_pdf009_R` | `quid intellectualis virtus conterat` | `quid intellectualis virtus conferat` | `quid intellectualis virtus conferat` | Förhindrar motsatt betydelse: "bidrar med" (`conferat`), inte "krossar/sliter ut" (`conterat`). |
| `p017_pdf009_R` | `se dimoverinon patitur` | `se dimoveri non patitur` | `se dimoveri non patitur` | Synliggör negationen i beskrivningen av viljans ståndaktighet. |
| `p018_pdf010_L` | `quis ditiget … quæ ignerat … DEUIM` | `quis diliget … quae ignorat … DEUM` | `quis diliget … quæ ignorat … DEUM` | Återställer Augustinuscitatet (*De Trinitate* VIII.4). |
| `p019_pdf010_R` | `omni prorsus navo carere debet` | `omni prorsus naevo carere debet` | `omni prorsus nævo carere debet` | Räddar Wolffs citat: "vara fri från varje fläck/brist" (`nævo`), inte "flitig" (`navo`). |
| `p020_pdf011_L` | `officio tuo satisfecerit intellectus`, `pag. 57 18` | `officio suo …`, `pag. 57. 58.` | `officio suo satisfecerit intellectus`, `pag. 57. 58.` | Rättar pronomenet ("sin egen plikt", inte "din") och sidhänvisningen till Wolff. |
| `p021_pdf011_R` | `Poluit voluntatem`, `Ivadentes`, `Θεῶ Mora δόξa.` | `Posuit voluntatem`, `svadentes`, `[korrupt]` | `Posuit voluntatem`, `svadentes`, `Θεῷ Μόνῳ δόξα.` | Räddar avslutningen: Gud "satte" (`Posuit`, ej `polluit`) viljan som drottning; grekisk slutformel återställd. |
| `p022_pdf012_L` | `ISRAEL MIMELÆUS, Ofrebotn.` | `ISRAEL AEIMELAEUS, Ostrobotn.` | `ISRAEL ÆIMELÆUS, Ostrobotn.` | Korrigerar gratulantens släktnamn (Æimelæus) och nation. |

### Konkreta exempel där rå-OCR annars hade ändrat filosofin

1. **`sensum` → `lenium`/`lentum` (`p009_pdf005_R`, Cap. I § II):** Båda OCR-motorerna förväxlade långt `ſ` med `l` i `sensum perfectionis in voluptate durabili secum fert`. I stället för att kunskapsförmågan för med sig "en känsla av fullkomlighet i varaktig glädje" (en wolffiansk kärnpunkt om intellektuell lust) hade översättaren fått en korrupt eller felaktig fras om något "långsamt".
2. **`nexum` → `vexum` och `conferat` → `conterat` (`p015`, `p017`, Cap. II §§ I, III):** På `p015` inleds själva definitionen av avhandlingens huvudbegrepp med `Per nexum aliud non intelligimus...`, vilket i PP-OCRv6 blev `Per vexum`. Två sidor senare frågar texten vad den intellektuella dygden *bidrar med* till viljeakten (`quid intellectualis virtus conferat`), vilket PP-OCRv6 gjorde till `conterat` ("krossar/nöter ned") — en direkt vändning av tesen.
3. **`Posuit` → `Poluit` (`p021_pdf011_R`, Cap. II § IV):** I slutparagrafen beskriver avhandlingen hur det Högsta väsendet "satte viljan som handlingarnas drottning och fogade förståndet till henne som rådgivare" (`Posuit voluntatem tamquam Reginam actionum`). PP-OCRv6:s `Poluit` ligger farligt nära `polluit` ("besudlade"), vilket hade fördärvat slutmetaforen.

## 5. Kvarvarande osäkerheter och rekommendation inför Gemma-översättning

Inga passager är `[OLÄST]`. Fem ställen i originaltrycket uppvisar sannolika **sättnings- eller namnfel i själva 1745 års tryck** och har därför bevarats i arbetsbasen med öppna `[OSÄKER: ...]`-markörer i stället för tysta emendationer:

- **`B-D05-01` (`p005_pdf003_R`):** `uti EDEN widare Gynnande åtancka` — sannolikt tryckfel för `EDER`.
- **`B-D06-01` (`p006_pdf004_L`):** `bland Kapade tingen` — sannolikt tryckfel för `skapade`.
- **`B-I02-01` (`p009_pdf005_R`):** `eidem fini destinata esse reprehenduntur` — sannolikt tryckfel för `deprehenduntur` ("befinnes/påträffas"); får inte översättas som "klandras".
- **`B-I05-01` (`p013_pdf007_R`):** `MEDEMNUS ERETRIENSIS` — avser sannolikt Menedemos från Eretria (jfr Plutarchos *De virtute morali*).
- **`B-G22-01` (`p022_pdf012_L`):** `tuojurs` och `compler` i den franska gratulationen — tydliga tryckfel för `toujours` och `combler`.

**Rekommendation:** Skicka den bildkontrollerade arbetsbasen i `14_Browallius_1745_De_virtutibus_Gemma_underlag_v0.1.md` direkt till Gemma 27B för en första komplett arbetsöversättning. Instruera modellen att särskilt bevaka den dubbla negationen i Cap. II § III (`Insuper non statuere non audemus`, `p020`), distinktionen `de jure` / `de facto` (`p019`), de återgivna rösterna (Wolff, Thümmig, Wanochius, Baumeister, Aristoteles, Augustinus) samt att lämna de fem `[OSÄKER]`-markörerna synliga i granskningslistan inför slutredigering.
