# Fria Klassiker: kvalitetsgranskning av Dual-OCR och faksimilunderlag

## Sleincour / Stenhagen, *Cognitio omnipræsentiae divinæ* (1771)

**Version:** 0.1 · **Datum:** 21 december 2026  
**Bedömt material:** `pages_split/` (18 delade faksimilsidor), Dual-OCR (`ppocrv6` och `catmus`), `disagreement_report.json`/`.md`, `ppocrv6_normalized.txt` och `ppocrv6_diplomatic.txt` samt `catalog_meta.json`.  
**Status:** kvalitetsgranskning med fullständig visuell bildkontroll av samtliga 18 sidor och delförstoringar av den grekiska dedikationen (p002–p003). Den framtagna arbetsbasen är en preliminär AI-granskad lästext för översättning i Gemma 27B — inte en mänskligt slutkollationerad kritisk utgåva.

## 1. Samlad bedömning

**Dual-OCR-underlaget för den latinska brödtexten (§§ I–X, p005–p017) är ovanligt starkt, men råtranskriptionen kunde inte skickas direkt till översättning utan fullständig faksimilkontroll.** Den sammanlagda oenigheten mellan PP-OCRv6 och CATMuS är bara 1,86 % på teckennivå (5,63 % på ordnivå) över alla 18 sidor, och under 1,0 % på varje enskild latinsk brödtextsida. Ändå rymde både de flaggade oenigheterna och de ställen där modellerna var *eniga* flera allvarliga fel som hade förvanskat personnamn, meningsinledningar, grekiska citat, svensk vers och enskilda moralfilosofiska satser.

De största felen låg i paratexterna (p001–p004 och p018): båda OCR-modellerna missade anfanger (`Ὡ` på p002, `H` på p004 och den illustrerade anfangen `E` i avhandlingens allra första ord `Eum` på p005), förvanskade släktnamnet **MATHESIO** på två dedikationsmottagare till `MAPHESTO` respektive `MA PHESIO`/`MAFTIESTeS`, och föll isär på den polytona grekiskan på p002–p003 (66,09 % teckenoenighet på p003). Dessutom visade den fullständiga bildkontrollen att **enighet mellan två OCR-system inte bevisar korrekthet**: båda modellerna läste exempelvis kursivt `h` som `b` i fem ord på p018 (`mibi`, `bac`, `bæc`, `bumanarum`, `bonestissimis`), `malefactis` som `maletactis` på p014 och `vitiosa` som `vitiofa` på p013.

Efter visuell kontroll av samtliga 18 sidor och upplösning av 63 dokumenterade läsbeslut (alla 46 flaggade oenigheter i `disagreement_report.json` samt 17 kritiska delade OCR-fel och sammanfogade block) bedöms arbetsbasen som **redo som granskningsbart översättningsunderlag för Gemma 27B**. Inga textställen förblir olästa i faksimilet.

## 2. Vad som har kontrollerats

Samtliga filer i det levererade paketet för `20_Sleincour_Stenhagen_1771_Cognitio_omnipraesentiae_divinae` har granskats:

- `pages_split/p001_pdf001_S.jpg`–`p018_pdf018_S.jpg`: samtliga 18 sidbilder har inspekterats visuellt, med högupplösta delförstoringar av den grekiska dedikationstexten på p002 och p003.
- `02_transcript/dual_ocr/ppocrv6/*.txt` och `catmus/*.txt`: fullständig rad-för-rad-jämförelse över alla 18 sidor.
- `02_transcript/disagreement_report.json` och `.md`: kontroll av samtliga 46 listade ord-oenigheter.
- `02_transcript/ppocrv6_normalized.txt` och `catalog_meta.json`: verifiering av metadata, sidordning, paginering och datering mot titelbladet.

### Bildstruktur, omfattning och datering

Titelbladet (`p001_pdf001_S`) verifierar katalogmetadata i `catalog_meta.json`: **Uppsala universitet**, filosofiska fakulteten (`Consensu Ampliss. Facult. Philos. Ups.`), **Johannes Petrus Sleincour** (professor i moral och politik) som preses, **Fridericus Stenhagen** (`Ostrobothniensis`; i dedikationerna `F. P. STENHAGEN`, dvs. Fridericus Petri Stenhagen) som respondent, och disputationsdatum **8 maj 1771** (`In Auditorio Carolino Majori, Ad Diem 8. Maji 1771`) hos akademiboktryckaren **Johannes Edman**. Fördelningen av det intellektuella författarskapet mellan preses och respondent kan inte avgöras enbart från titelbladet, även om gratulationerna på p018 tilltalar respondenten som *Auctori*.

| Sid-ID | Tryckt sida / ark | Innehåll | Kontrollnivå |
|---|---|---|---|
| `p001_pdf001_S` | Onumr. [1] | Titelblad; handskriven bibliotekssignatur `L120 / 265` i marginalen | Full visuell kontroll |
| `p002_pdf002_S` | Onumr. [2] | Latinsk tillägnan till Gabriel och Petrus Nicolaus Mathesius + grekisk dedikation (början) med Cato/Scaliger-distikon; biblioteksstämpel `HELSINGIN YLIOPISTON KIRJASTO` | Full visuell kontroll + delförstoring |
| `p003_pdf003_S` | Onumr. [3] | Grekisk dedikation (fortsättning) + latinsk underskrift (`F. P. STENHAGEN`) | Full visuell kontroll + delförstoring |
| `p004_pdf004_S` | Onumr. [4] | Svensk dedikationsdikt (20 alexandriner) till föräldrarna Peter Stenhagen och Catharina Kemmer | Full visuell kontroll |
| `p005_pdf005_S` | Onumr. [s. 3], ark `A 2` | `D. D. §. I.` (början), med träsnittsvinjett och illustrerad anfang `E` (`Eum certe...`) | Full visuell kontroll |
| `p006_pdf006_S` | Tryckt s. `4` | § I (slut) och § II (början) | Full visuell kontroll |
| `p007_pdf007_S` | Tryckt s. `5`, ark `A 3` | § II (fortsättning) | Full visuell kontroll |
| `p008_pdf008_S` | Tryckt s. `6` | § II (slut) och § III (början) | Full visuell kontroll |
| `p009_pdf009_S` | Tryckt s. `7` | § III (slut) och § IV (början) | Full visuell kontroll |
| `p010_pdf010_S` | Tryckt s. `8` | § IV (slut); kustod `§. V.` | Full visuell kontroll |
| `p011_pdf011_S` | Tryckt s. `9`, ark `B` | § V (början) | Full visuell kontroll |
| `p012_pdf012_S` | Tryckt s. `10` | § V (slut) och § VI (början) | Full visuell kontroll |
| `p013_pdf013_S` | Tryckt s. `11`, ark `B 2` | § VI (slut) och § VII (början) | Full visuell kontroll |
| `p014_pdf014_S` | Tryckt s. `12` | § VII (slut) och § VIII (början) | Full visuell kontroll |
| `p015_pdf015_S` | Tryckt s. `13`, ark `B 3` | § VIII (slut) och § IX (början) | Full visuell kontroll |
| `p016_pdf016_S` | Tryckt s. `14` | § IX (slut) och § X (början) | Full visuell kontroll |
| `p017_pdf017_S` | Tryckt s. `15` | § X (slut) + slutvinjett | Full visuell kontroll |
| `p018_pdf018_S` | Onumr. [16] | Två latinska gratulationer till respondenten (`H. H.` i kursiv, `J. ROOS.` i antikva) | Full visuell kontroll |

**Anmärkning om paginering och noter:** Avhandlingen har inga blanka sidor i paketet och **inga originalfotnoter** på någon av de 18 sidorna. Tryckt paginering börjar på `p006` med `) 4 (` eftersom titel- och dedikationsbladen (4 sidor) följs av huvudtextens onumrerade första sida (`p005`, arksignatur `A 2`), vilket motsvarar tryckt s. [3].

## 3. Bedömning av varje steg

| Steg | Bedömning | Underlag och betydelse |
|---|---|---|
| Bildunderlag (`pages_split`) | Mycket gott | Samtliga 18 sidor är skarpt skannade med hög kontrast, obetydligt genomslag och utan avskurna marginaler. Alla tecken går att kontrollera visuellt. |
| PP-OCRv6 | Starkt på antikva-latin, svagt på anfanger och grekiska ligaturer | Under 1 % fel på de latinska brödtextsidorna, men missar anfanger (`Ὡ`, `H`, `E`), förväxlar `ſ`/`f` i enstaka ord (`fejungi`, `confervari`, `vitiofa`), tappar paragraftecken (`§. V.` blir `.`, `§. IX.` blir `Ø. IX.`) och läser kursivt `h` som `b`. |
| CATMuS | Bra komplement på enstaka latinska ord, havererar på grekiska | Rättar flera av PP-OCRv6:s fel (`Optimi`, `sejungi`, `præsentia`, `ea`, `pœnæ`, `conservari`, `pulchrum`), men introducerar betydligt fler `ſ`→`f`-fel (`ufuram`, `penfare`, `fimul`, `impenfius`, `defiderium`, `fervaverit`), skapar falska ord (`carum`, `eum`, `Tux`, `præmias`) och faller helt isär på grekiskan på p002–p003. |
| Oenighetsmönster (`disagreement_report`) | Mycket användbart filter, men inte heltäckande | Fångade effektivt grekiskan (p002–p003), titelbladet (p001) och lokala latinska avvikelser, men fångade av princip inte de 17 fall där båda modellerna gjorde samma fel (t.ex. `Eum`, `Ostrobotbniensis`, `maletactis`, kursivt `b`/`h`). |
| Läsordning, kustoder och noter | Ren struktur efter redaktionell rensning | Enkel enspaltig layout utan originalnoter. Däremot hade kustoder och arksignaturer på fem sidor klistrats in i brödtexten (`delectatioA= nis`, `cessatio-`, `ob11.`, `tiב`), vilket nu rensats. |

## 4. Dokumenterade läsbeslut med bildbelägg

Samtliga 63 bildkontrollerade läsbeslut finns maskinläsbart i `20_Sleincour_Stenhagen_1771_Cognitio_omnipraesentiae_divinae_lasbeslut_v0.1.json`. Nedan redovisas de fall där felaktig OCR annars hade förändrat filosofin, logiken, personidentifikationen eller textens begriplighet.

### 4.1 Centrala exempel på betydelsebärande läsbeslut

| Sid-ID | PP-OCRv6 | CATMuS | Bildkontrollerad läsning | Varför läsningen spelar roll |
|---|---|---|---|---|
| `p002` | `DNO GABRIEL MAPHESTO.` / `TETR.NC. MA PHESIO` | `D.NO GABRIEL MAFHESI&.` / `FETR.EMC. MAFTIESTeS` | `D:NO GABRIELI MATHESIO.` / `PETR. NIC. MATHESIO,` | Identifierar de verkliga dedikationsmottagarna: domprosten och teologiprofessorn Gabriel Mathesius i Uppsala samt kyrkoherden Petrus Nicolaus Mathesius i Pyhäjoki. |
| `p002` | `ς δύναμαι ... ΙΣHΠΟΣ ΣΚΑΛΑΝΟΣ` | `ς ωύναμιαι ... IOEHHOE ERAAANOE` | `Ὡς δύναμαι ... ΙΩΣΗΠΟΣ ΣΚΑΛΑΝΟΣ` | Återställer tappad anfang `Ὡ` samt namnet på Joseph Scaliger som grekisk översättare av Dionysius Catos distikon. |
| `p004` | `Tär vill...` / `sag ser...` | `Iar vill...` / `ag ser...` | `Här vill...` / `Jag ser...` | Återställer tappad anfang `H` och subjektet `Jag` i den svenska dedikationsdikten, tillsammans med rättade `ä`/`ö`-tecken (`Ädel`, `bär`, `vörda`, `sällhet`, `väl`). |
| `p005` | `C. I. / um certe in finem` | `S. I. / um certe in finem` | `§. I. / Eum certe in finem` | Båda modellerna missade den illustrerade anfangen `E` i avhandlingens öppningsord (*Eum certe in finem*, ”Just i det syftet...”). |
| `p007` | `fejungi` | `seiungi` | `sejungi` | Centralt verb i § II:s metafysiska fråga om huruvida Guds närvaro kan skiljas från hans verksamhet (*ab operatione ejus sejungi*). |
| `p010` | `ca sæpius designare` | `ea sæpius designare` | `ea sæpius designare` | Pronomenet `ea` korresponderar med `quæ` i § IV:s affektpsykologiska tes: när uppmärksamheten på Gud hindras begår vi sådant som vi i normalt tillstånd aldrig skulle ha företagit oss. |
| `p012` | `earum nobis usuram` | `carum nobis ufuram` | `earum nobis usuram` | CATMuS:s `carum` (”dyrbara”) förvanskar syftningen i § VI; `earum` syftar på de skapade tingen vilkas bruk (*usuram*) Gud upplåter åt oss. |
| `p014` | `tyrannidem quasi ipirantes` | `tyrannidem quasi lpirantes` | `tyrannidem quasi spirantes` | Participet `spirantes` (”som liksom andas tyranni”) försvann hos båda modellerna; avgörande för bilden av förtryckarnas hot i § VII. |
| `p014` | `maletactis offendere` | `maletactis offendere` | `malefactis offendere` | Delat OCR-fel; `malefactis` (”med missgärningar”) bär § VIII:s slutsats om varför den fromme inte kan kränka Gud. |
| `p016` | `confervari ac dirigi` / `cum Deo` | `conseruari ac dirigi` / `eum Deo` | `conservari ac dirigi` / `cum Deo` | I § IX: `conservari` (”bevaras/uppehållas”) är teologiskt centralt, och `eum Deo` i CATMuS förstör syntaxen i *qui cum Deo ... consvetudinem junxit* (”den som har knutit umgänge med Gud”). |
| `p016–p017` | `ob11. / liviscimur` | `obli¬ / liviscimur` | `ob- / liviscimur` (`obliviscimur`) | Rensar kustoden och återställer § X:s nyckelsvar på samtidsförfallet: *obliviscimur, Deum esse præsentem* (”vi glömmer att Gud är närvarande”). |
| `p018` | `mibi`, `bac`, `bæc`, `bumanarum`, `bonestissimis` | samma fem fel | `mihi`, `hac`, `hæc`, `humanarum`, `honestissimis` | Kursivens `h` förväxlades med `b` av båda modellerna; särskilt `bonestissimis` → `honestissimis` (”hedervärdaste strävanden”) och `bumanarum` → `humanarum` (”mänskliga angelägenheter”) påverkar innebörden direkt. |

### 4.2 Originalets egna tryckfel (1771 års tryck)

Vid den visuella kontrollen har 17 tryckfel i själva 1771 års originaltryck kunnat skiljas från OCR-fel (bl.a. flera upp-och-nedvända `u` satta som `n`). De behålls öppet i arbetsbasen med korta `[REDAKTION: tryckfel för ...]`-noter så att Gemma inte vilseleds och så att ingen tyst emendation sker:

- **Grekiska tryckfel (p002–p003):** `αἰδεσιματατοι` (för `αἰδεσιμώτατοι`), `ἐνόμασιν` (för `ὀνόμασιν`), `αἱρετάτερον` (för `αἱρετώτερον`), `ἐγγώμιον` (för `ἐγκώμιον`).
- **Latinska tryckfel (p006–p018):** `sumendes` (p006, för `sumendas`), `atributi` (p007, enkelt `t`), `nltra` (p007, för `ultra`), `pugnat` (p008, för `pugnant`), `infimitas` (p008, för `infirmitas`), `utiqne` (p008, för `utique`), `debeamns` (p009, för `debeamus`), `benignissimnm` (p011, för `benignissimum`), `simulquæ` (p013, för `simulque`), `causla` (p013, för `caussa`), `persvader` (p016, för `persvadet`), `oculis divinus` (p017, för `oculus divinus`, jfr `si illum`), `reum` och `uberrina` samt `pereunis` (p018, för `rerum`, `uberrima`, `perennis`).

## 5. Kvarvarande osäkerheter och rekommendation inför Gemma-översättning

- **Kvarvarande `[OLÄST]`/`[OSÄKER]`-frågor:** **0 st.** Samtliga 18 sidor är tydligt tryckta och varje ord har kunnat fastställas mot faksimilet. Två historiskt-bibliografiska detaljer förblir dock medvetet oupplösta i källtexten eftersom de inte står i trycket: gratulanten `H. H.` på p018 samt den förkortade ämbetsbeteckningen `Dist. Adj.` på p002. De ska inte gissas fram under översättningen.
- **Kontrollens gräns:** Alla 18 sidor har granskats visuellt av AI mot det levererade faksimilet, men ingen oberoende mänsklig filologisk kollation eller jämförelse med andra exemplar av 1771 års tryck har gjorts. Arbetsbasen är därför ett preliminärt, granskningsbart översättningsunderlag och inte en färdig kritisk utgåva.
- **Rekommendation:** Gå direkt vidare till svensk arbetsöversättning i Gemma 27B utifrån `20_Sleincour_Stenhagen_1771_Cognitio_omnipraesentiae_divinae_Gemma_underlag_v0.1.md`. Översätt den grekiska dedikationen (p002–p003) direkt från grekiskan, behåll den svenska dedikationsdikten (p004) som egen 1700-talsparatetxt utan att modernisera sönder den, och lägg särskild omsorg vid de metafysiska distinktionerna i § II, affektanalysen i § IV, den sociala dygdeetiken i §§ V–IX och den frihetstida samhällskritiken i § X.
