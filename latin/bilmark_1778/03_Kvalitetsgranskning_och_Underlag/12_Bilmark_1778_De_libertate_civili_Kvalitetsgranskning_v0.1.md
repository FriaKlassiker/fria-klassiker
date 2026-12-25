# Fria Klassiker: kvalitetsgranskning av dual-OCR och källunderlag

## Bilmark / Arckenholtz, *De libertate civili* (1778)

**Version:** 0.1 · **Datum:** 21 december 2026  
**Bedömt material:** samtliga 17 delade faksimilsidor (`pages_split/*.jpg`), `catalog_meta.json`, dual-OCR-utdata (`ppocrv6` och `catmus`), `ppocrv6_diplomatic.txt`, `ppocrv6_normalized.txt` samt `disagreement_report.json` och `.md`.  
**Status:** kvalitetsgranskning och preliminär bildkontrollerad arbetsbas. Ingen ny kritisk utgåva eller mänskligt slutgranskad referenstranskription.

## 1. Samlad bedömning

**Dual-OCR-underlaget för *De libertate civili* (1778) håller väsentligt högre grundkvalitet än den äldre kedjan för Mesterton (1751), men är ändå inte färdigt för direkt översättning utan bildkontroll.** Den normaliserade teckenoenigheten mellan PP-OCRv6 och CATMuS är låg (0,95 % på teckennivå, 4,75 % på ordnivå, 101 flaggade ordoenigheter), och brödtextens latinska sidor är överlag väl återgivna. Samtidigt avslöjar visuell kontroll av samtliga 17 faksimilsidor flera allvarliga bortfall och läsfel där **båda modellerna misslyckas samtidigt** — och därför inte ens syns i oenighetsrapporten.

De tyngsta exemplen visar varför enbart mekanisk sammanslagning av två OCR-motorer inte räcker:

- På första dedikationssidan (`p003_pdf002_L`) utelämnar båda modellerna de två största raderna på sidan (`JOHANNI. / IGNATIO.`), så att dedikationens adressat helt försvinner.
- På titelbladet (`p002_pdf001_R`) kapar båda modellerna huvudtiteln till `LIBERTA / ILI,` i stället för `LIBERTATE / CIVILI,`.
- På s. 7 (`p012_pdf006_R`, § V) förvanskas det grekiska nyckelordet **`ἀκμὴν`** (”höjdpunkt/spets”) till obegripliga `α’καὶ`.
- I den andra dedikationen (`p004_pdf002_R`) läser PP-OCRv6 `Rudiorum meorum primitias` och CATMuS `fudtorum` i stället för **`studiorum`** (”mina studiers förstlingsfrukter”).
- På s. 10 (`p015_pdf008_L`, not a) faller notmarkören `(a) Vid.` bort i PP-OCRv6 och Propertius-hänvisningen blir bok 8 i stället för bok 3 (`Libr. 3. Eleg. I.`).
- Originaltrycket innehåller dessutom sju tydliga **sättfel i själva 1700-talstrycket** (`iufortunii`, `actlonibus`, `consistic`, `sed` för troligt `seu`, `civisis`, `disere`, `Ptincipatus`), varav `Insurrectio (a) sed facultas` på s. 5 (`p010_pdf005_R`) direkt påverkar meningsbyggnaden.

**Samtliga 17 delade sidor har nu granskats visuellt mot faksimilet, alla 101 flaggade ordoenigheter och samtliga upptäckta gemensamma OCR-bortfall har lösts, och originalets sättfel har dokumenterats öppet utan tyst emendation.** Den levererade arbetsbasen (`12_Bilmark_1778_De_libertate_civili_arbetsbas_v0.1.txt`) och Gemma-underlaget (`12_Bilmark_1778_De_libertate_civili_Gemma_underlag_v0.1.md`) är därmed redo för en första kontrollerad arbetsöversättning i Gemma 27B.

## 2. Vad som har kontrollerats

Samtliga filer i det bifogade arkivet har granskats:

- `catalog_meta.json`: katalogmetadata (preses, respondent, år, universitet, titel).
- `pages_split/p001_pdf001_L.jpg`–`p017_pdf009_S.jpg`: samtliga 17 delade faksimilsidor har inspekterats visuellt i helsida, och 10 riktade högupplösta beskärningar har tagits ut för svårlästa ord, kursiv ligatur, grekiska och misstänkta tryckfel.
- `02_transcript/dual_ocr/ppocrv6/*.txt` och `catmus/*.txt`: fullständig jämförelse mot bilderna.
- `02_transcript/disagreement_report.json` och `.md`: genomgång av samtliga 101 flaggade ordoenigheter.
- `02_transcript/ppocrv6_normalized.txt` och `ppocrv6_diplomatic.txt`: kontroll av sidordning, radavstavningar, kustoder, arksignaturer och fotnotsplacering.

**Kontrollens gräns:** Bedömningen är en preliminär AI-stödd faksimilkontroll av ett enda digitaliserat exemplar (Uppsala UB-exemplaret via Filosofia.fi). Ingen kollation mot andra exemplar och ingen oberoende mänsklig slutkorrekturläsning har gjorts.

### Bildstruktur och datering

| Sid-ID | Tryckt sida | Innehåll | Visuell kontroll |
|---|---|---|---|
| `p001_pdf001_L` | onumrerad | Tomt försättsblad (blank sida framför titelbladet). | Full helsida |
| `p002_pdf001_R` | onumrerad | Titelblad. Handskriven blyertsanteckning upptill: `Uppsala U.B. 15/3 28` och `147`. | Full helsida |
| `p003_pdf002_L` | onumrerad | Dedikation 1 (latin) till Johan Ignatius, vicepresident vid Åbo hovrätt. | Full helsida |
| `p004_pdf002_R` | onumrerad | Dedikation 2 (latin, kursiv) till morbrodern mag. Erik Lencqvist, kyrkoherde och prost i Orivesi och Eräjärvi. | Full helsida + 2 beskärningar |
| `p005_pdf003_L` | onumrerad | Dedikation 3 (svenska, 1700-talskursiv) till modern fru Hedvig Arckenholtz, född Roering. | Full helsida |
| `p006_pdf003_R` | [1] | Prydnadsvinjett, § I börjar. Arksignatur `A`, kustod `que`. | Full helsida |
| `p007_pdf004_L` | 2 | § I avslutas, § II börjar. Kustod `to`. | Full helsida |
| `p008_pdf004_R` | 3 | § II avslutas, § III börjar. Arksignatur `A 2`, kustod `tatis`. | Full helsida + 2 beskärningar |
| `p009_pdf005_L` | 4 | § III avslutas, § IV börjar. Kustod `ximum`. | Full helsida |
| `p010_pdf005_R` | 5 | § IV fortsätter (med hänvisningar `(a)` och `(b)`). Arksignatur `A 3`, kustod `strin-`. | Full helsida + 3 beskärningar |
| `p011_pdf006_L` | 6 | § IV avslutas (hänvisning `(c)`), följt av originalnoterna `(a)`–`(c)` (Montesquieu på franska/latin). Kustod `§. V.`. | Full helsida |
| `p012_pdf006_R` | 7 | § V (med grekiskt `ἀκμὴν`). Kustod `cum,`. | Full helsida + 2 beskärningar |
| `p013_pdf007_L` | 8 | § V avslutas, § VI börjar (hänvisningar `(a)`–`(c)`: Propertius, Livius, Anacharsis). Kustod `vel`. | Full helsida + 1 beskärning |
| `p014_pdf007_R` | 9 | § VI fortsätter (Aten, Sparta, Rom, Venedig). Arksignatur `B`, kustod `gitur`. | Full helsida |
| `p015_pdf008_L` | 10 | § VI avslutas (franskt Montesquieu-citat, `(d)`), originalnoterna `(a)`–`(d)`, § VII börjar. Kustod `tis;`. | Full helsida + 1 beskärning |
| `p016_pdf008_R` | 11 | § VII fortsätter (monarki, demokrati, aristokrati, greker och perser). Arksignatur `B 2`, kustod `si`. | Full helsida + 1 beskärning |
| `p017_pdf009_S` | 12 | § VII avslutas (Rom, Aristoteles-kritik), originalnot `(a)` (återanvänd bokstav), `S. D. G.` och slutvinjett. | Full helsida |

**Datering och roller verifierade mot titelbladet (`p002_pdf001_R`):** Avhandlingen framlades vid Kungliga akademien i Åbo (`in Reg. Academ. Aboënsi`) under preses **Mag. Johan Bilmark** (`MAG. JOHANNE BILMARK`, professor i historia och praktisk filosofi) av stipendiaten och respondenten **Abraham Erik Arckenholtz** (`ABRAHAMUS ERICUS ARCKENHOLTZ, Nylandus`, `Stipendiarius ARCKENHOLTZIANUS`) den **12 december 1778** (`die XII Decembr. Anni R. S. MDCCLXXVIII`). Tryckare: **Johan Christopher Frenckell**. Samtliga kataloguppgifter i `catalog_meta.json` stämmer med titelbladet. Titelbladet ensamt avgör inte hur det intellektuella författarskapet fördelades mellan preses och respondent.

## 3. Bedömning av varje steg

| Steg | Bedömning | Underlag och betydelse |
|---|---|---|
| Bildunderlag | Mycket gott | Samtliga 17 delade sidor är skarpa, väl kontrastrika och fullt läsbara. Genomslag finns på några sidor (t.ex. `p003`, `p006`) men stör inte bildläsningen. |
| PP-OCRv6 | God brödtext, brister i rubriker, kursiv och grekiska | Klarar antikva brödtext väl (bevarar bl.a. långt `ſ` i 92 förekomster), men kapar stora versalrader (`LIBERTA / ILI,`, `JOHANNI. IGNATIO.`), tappar anfanger (`Ut`, `Est`), läser grekiskt `ἀκμὴν` som `α’καὶ` och tappar `(a) Vid.` i not på s. 10. |
| CATMuS | Värdefull som kontroll, svag på kursiv och svenska | Rättar flera av PP-OCRv6:s fel i antikva (t.ex. `sponte`, `quid`, `Loix`, `eorum`, `adspirant`, `compotes`, `insignia`, `Libr. 3`), men förväxlar systematiskt kursivt `h`/`b`, `ſ`/`f` och svenskt `w`/`k` (17,47 % ordoenighet på `p005`, 12,26 % på `p004`). |
| Oenighetsmönster | Nyttig men otillräcklig ensam | Flaggade 101 ordoenigheter (högst på svenska `p005` med 3,93 % tecken och kursiva `p004` med 3,14 %). Missade dock alla ställen där båda modellerna föll samtidigt (titelblad, Johan Ignatius, `ἀκμὴν`, anfanger). |
| Läsordning, sidövergångar och noter | Kräver redaktionell uppstädning | Kustoder och arksignaturer blandas in i råtexten (`quan0`, `libera2`, `5. v.`, `Bene iB`), och avstavningar över sidgräns (`adeo-que`, `quan-to`, `liber-tatis`, `pro-ximum`, `ob-stringatur`, `inimi-cum`, `i-gitur`, `la-tis`) måste kopplas samman. Notbokstaven `(a)` återanvänds tre gånger (s. 6, s. 10, s. 12) och behöver unika ID (`B-N01`–`B-N08`). |

## 4. Dokumenterade läsbeslut med bildbelägg

Samtliga 101 ordoenigheter i `disagreement_report.json` samt 16 gemensamma OCR-bortfall har lösts mot faksimilbilderna och lagrats strukturerat i `12_Bilmark_1778_De_libertate_civili_lasbeslut_v0.1.json`. Tabellen nedan redovisar de viktigaste besluten.

| Sid-ID (tryckt s.) | PP-OCRv6 | CATMuS | Fastställd läsning | Betydelse för innehåll och översättning |
|---|---|---|---|---|
| `p002_pdf001_R` (titel) | `LIBERTA / ILI,` · `JOHANNI` | `LIBERTA / ILI,` · `JOHANN` | `LIBERTATE / CIVILI,` · `JOHANNE` | Återställer full titel och korrekt ablativform. |
| `p003_pdf002_L` (ded. 1) | *(saknas)* | *(saknas)* | `JOHANNI. / IGNATIO.` | Återställer dedikationens adressat (vicepresident Johan Ignatius). |
| `p004_pdf002_R` (ded. 2) | `ERIC LENCGV IST` · `t specimen` · `Rudiorum` · `balitum` | `ERIO IITIOSUTOES` · `t specimen` · `fudtorum` · `balitum` | `ERICO LENCQVIST` · `Ut specimen` · `studiorum` · `halitum` | Återställer adressatnamnet och meningen: ”mina studiers förstlingsfrukter” och ”intill mitt sista andetag”. |
| `p005_pdf003_L` (ded. 3) | `VVid`, `tilfaͤlle`, `wàg`, `wordnad` | `uid`, `iordnad`, `dugdenes iag`, `icordnad` | `Wid`, `tilfälle`, `wäg`, `wördnad` (samt 16 övriga ord) | Komplett återställd svensk 1700-talsdedikation till modern Hedvig Arckenholtz. |
| `p006_pdf003_R` (s. [1]) | `Ist ea` · `filvis` · `optimum fit` | `ust ea` · `silvis` · `optimum sit` | `Est ea` · `silvis` · `optimum sit` | Återställer inledningsverbet (`Est`), ”skogar” (`silvis`) och konjunktiv `sit` (”är”, inte ”blir”). |
| `p007_pdf004_L` (s. 2) | `causla` · `oeestro` · `quan0` | `caussa` · `aestro` · `quanto` | `caussa` · `œstro` · `quan-` (+ `to` på s. 3) | Bevarar ”självsvåldets yrsel” (`licentiæ œstro`) och korrelationen `tanto … quanto`. |
| `p008_pdf004_R` (s. 3) | `centetur` · `sponto` · `§ m.` · `libera2` | `censetur` · `sponte` · `§. III.` · `libera 2` | `censetur` · `sponte` · `§. III.` · `liber-` (+ `tatis` på s. 4) | Rättar nyckelordet `sponte` i frihetsdefinitionen och paragrafnumreringen. |
| `p009_pdf005_L` (s. 4) | `iplo` · `ulus` | `ipfo` · `ufus` | `ipso` · `usus` | Återställer centralt begrepp (`ejusdem usus`, frihetens bruk). |
| `p010_pdf005_R` (s. 5) | `infurgendi` · `pœnarum` · `fub` | `insurgendi` · `panarum` · `sub` | `insurgendi` · `pœnarum` · `sub` | Rättar juridisk-politiska termer i § IV. |
| `p011_pdf006_L` (s. 6) | `qusd` · `des Laix` · `5. v.` | `quid` · `des Loix` · `§. V.` | `quid` · `des Loix` · *(kustod borttagen)* | Återställer Montesquieus *Loix* och rensar bort kustod. |
| `p012_pdf006_R` (s. 7) | `S` · `α’καὶ libertatis` | `§. V.` · *(förvanskat)* | `§. V.` · **`ἀκμὴν`** `libertatis` | Återställer grekiskt nyckelord: oavhängighet som ”frihetens höjdpunkt”. |
| `p013_pdf007_L` (s. 8) | `bumiliter` · `babere` · `corum` | `humiliter` · `habere` · `eorum` · `esttenx` | `humiliter` · `habere` · `eorum` · `effrenæ` | Återställer Livius-citatet och ”tygellöst självsvåld” (`effrenæ licentiæ`). |
| `p015_pdf008_L` (s. 10) | `Lib 8. Eleg. I.` · `a se lacis;` | `libi 3. Eleg. I.` · `a se latis;` | `(a) Vid. Libr. 3. Eleg. I.` · `a se la-` (+ `tis;`) | Återställer notmarkör, korrekt Propertius-bok (3, inte 8) och ”lagar som de själva stiftat” (`a se latis`). |
| `p016_pdf008_R` (s. 11) | `adipirant` · `compores` | `adspirant` · `compotes` | `adspirant` · `compotes` | Rättar verbet `adspirant` och idiomet `votorum fiant compotes`. |
| `p017_pdf009_S` (s. 12) | `sefe` · `inlignia` | `sese` · `insignia` | `sese` · `insignia` | Återställer ”kungatitel och värdighetstecken” (`Regis titulus & insignia`). |

### Konkreta exempel där OCR-fel annars hade ändrat innebörden eller logiken

1. **Grekiskt nyckelord förvanskat (`p012_pdf006_R`, s. 7, § V):** I kritiken mot dem som sätter oavhängighet över lagbunden frihet skriver Bilmark `Commendant independentiam, veluti ἀκμὴν libertatis` (”De prisar oavhängighet som själva höjdpunkten av frihet”). PP-OCRv6 läste `α’καὶ`, vilket hade gjort satsen obegriplig eller lett en översättningsmodell till gissningar. Beskärningen `p012_akmen.png` visar otvetydigt `ἀκμὴν`.
2. **Försvunnen dedikationsadressat (`p003_pdf002_L`):** Både PP-OCRv6 och CATMuS hoppade över de stora versalraderna `JOHANNI. / IGNATIO.`. En översättning direkt på OCR-texten hade tillägnat avhandlingen en anonym vicepresident vid Åbo hovrätt.
3. **Betydelseglidning i dedikation 2 (`p004_pdf002_R`):** PP-OCRv6:s `Rudiorum meorum primitias` hade gett ”förstlingsfrukterna av mina grövre/outbildade (arbeten)” i stället för den konventionella akademiska blygsamhetsformeln `studiorum meorum primitias` (”förstlingsfrukterna av mina studier”).
4. **Sättfel som hotar meningsbyggnaden i § IV (`p010_pdf005_R`, s. 5):** I uppräkningen av falska kriterier på medborgerlig frihet står i trycket: `Nec libertatem modo memoratam absolvit vel Liberum veto ... vel Insurrectio (a) ſed facultas contra Magistratus pro re nata insurgendi`. Om `sed` läses bokstavligt som ”men” bryts den nekande uppräkningen (`nec ... vel ... vel ...`). Kontrollen mot beskärningen `p010_sed_seu.png` bekräftar att trycket verkligen har `ſed`, men att sammanhanget starkt talar för sättfel för `seu` (”eller / det vill säga”). Detta är markerat öppet som `B-IV-02`.

## 5. Kvarvarande `[OSÄKER]`-frågor och rekommendation inför Gemma-översättning

Inga svårlästa eller avskurna ställen kvarstår som `[OLÄST]`; samtliga tecken i trycket har kunnat avläsas säkert. Däremot finns **7 dokumenterade originaltryckfel** som medvetet har bevarats i arbetsbasen med `[OSÄKER: ...]`-markörer för att inte göra tysta emendationer i källtexten:

- `B-DED2-01` (`p004_pdf002_R`): `iufortunii` (upp-och-nervänt `n`, avsett `infortunii`).
- `B-II-01` (`p008_pdf004_R`, s. 3): `actlonibus` (sättfel för `actionibus`).
- `B-IV-01` (`p010_pdf005_R`, s. 5): `consistic` (sättfel för `consistit`).
- `B-IV-02` (`p010_pdf005_R`, s. 5): `sed` efter `Insurrectio (a)` (troligt sättfel för `seu`, ”eller / det vill säga”).
- `B-IV-03` (`p010_pdf005_R`, s. 5): `civisis` (sättfel för `civilis`).
- `B-VI-01` (`p013_pdf007_L`, s. 8): `disere` (sättfel för `dicere`).
- `B-VII-01` (`p015_pdf008_L`, s. 10): `Ptincipatus` (sättfel för `Principatus`).

Dessutom har originaltrycket i det franska Montesquieu-citatet på s. 6 (`p011_pdf006_L`, not B-N03) pluralformen `si un citoyen pouvoient` (där Montesquieus standardtext har `pouvoit`); denna har bevarats med redaktionell notering.

**Rekommendation:** Använd `12_Bilmark_1778_De_libertate_civili_Gemma_underlag_v0.1.md` direkt som indata till Gemma 27B. Säkerställ vid eftergranskning att (1) samtliga negationer i §§ I, IV, V och VII bevaras, (2) den franska Montesquieu-prosan i not `B-N01`, `B-N03` och i § VI översätts direkt från franskan med tydliga citatgränser, (3) den svenska dedikationen på `p005_pdf003_L` återges med hänsyn till sin historiska språkform, samt (4) konjekturen `sed` → `seu` (`B-IV-02`) redovisas öppet i `svenska_kommenterad.md`.
