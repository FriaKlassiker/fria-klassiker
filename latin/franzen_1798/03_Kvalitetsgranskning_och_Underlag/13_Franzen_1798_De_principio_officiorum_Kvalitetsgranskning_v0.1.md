# Fria Klassiker: kvalitetsgranskning och översättningsunderlag

## Frans Mikael Franzén / Karl Henrik Forssman, *De principio ultimo officiorum hominis* (1798)

**Version:** 0.1 · **Datum:** 21 december 2026  
**Work-ID:** `13_Franzen_1798_De_principio_officiorum`  
**Bedömt material:** 24 delade faksimilbilder (`pages_split/`), dual-OCR (`PP-OCRv6` och `CATMuS`), oenighetsrapport (`disagreement_report.json`/`.md`), normaliserad och diplomatisk transkription samt `catalog_meta.json`.  
**Status:** Fullständig visuell kvalitetsgranskning med bildbelägg samt preliminär arbetsbas för Gemma-översättning. Inte en textkritisk utgåva eller mänskligt slutkollationerad referenstranskription; ingen jämförelse med andra tryckexemplar har utförts.

---

## 1. Samlad bedömning

**Dual-OCR-underlaget för Franzén/Forssman 1798 är av betydligt högre grundkvalitet än äldre enkel-OCR-körningar, men de råa transkriptionerna (`PP-OCRv6` och `CATMuS`) kan inte lämnas direkt till översättning utan den bildkontrollerade revision som här genomförts.**

Den samlade teckenoenigheten mellan `PP-OCRv6` och `CATMuS` är låg (1,99 % tecken, 11,04 % ord, varav en stor del är `ſ`/`f`-växlingar i `CATMuS`). Trots det avslöjade den fullständiga visuella kontrollen av samtliga 24 sidor flera **kritiska fel som skulle ha stympat eller förvanskat filosofin** om man bara hade förlitat sig på `PP-OCRv6` eller automatisk sammanslagning:

1. **16 avklippta radslut på `p004_pdf003_L` (tryckt s. 2):** Uppslagsdelningen skar rakt genom högerkanten av vänstersidan så att slutstavelser och hela nyckelord — bland annat den tredje naturlagen `ratio` i `vis Mechanica, sensus, ratio` och negationen `non ho-minum societatem` — hamnade i vänstermarginalen på `p005_pdf003_R`. Båda OCR-motorerna tappade dessa ord på `p004`. De har nu återställts till 100 % med direkt bildbelägg.
2. **Förlorad antites i § 5 (`p009_pdf005_R`–`p010_pdf006_L`):** Båda OCR-motorerna tappade radsluten i `poëtam fere sensua-liter benevolum, philosophum autem rationaliter ho-nestum`, vilket i `PP-OCRv6` blev meningslöst (`fen / liter` respektive `rationaliter / nestum`).
3. **Bortfallen paragrafrubrik `§. 7.` (`p011_pdf006_R`):** `PP-OCRv6` missade hela rubriken `§. 7.` och läste i stället spilltext (`suae`) från motstående sida.
4. **Kustod sammanslagen med fotnot (`p023_pdf012_R`):** Brödtextkustoden `Qvam-` (för `Qvamvis` på s. 22) slogs i `PP-OCRv6` ihop med fotnotens fortsättning `tio` (av `ra-tio` från s. 20) till det fiktiva ordet `Qvamtio hominibus`.
5. **Känsliga negationer och facktermer:** `hand` i stället för `haud` (`p006`), `nee` för `nec` (`p012`), `son` för `non` (`p015`, CATMuS), `tellitur`/`cedlitur` för `tollitur` (`p019`), `prædicis` för `præditis` (`p020`), `cognostendi`/`cognosrendi` för `cognoscendi` (`p022`), `unitanem`/`unitaem` för `unitatem` (`p013`) samt `landem` för `laudem` (`p010`).

Med dessa fel rättade mot faksimilbilderna utgör den levererade `arbetsbas_v0.1.txt` och `Gemma_underlag_v0.1.md` ett **starkt, komplett och granskningsbart översättningsunderlag** för Fria Klassiker.

---

## 2. Vad som har kontrollerats

Samtliga filer i det bifogade paketet har granskats, och **samtliga 24 delade sidbilder (`p001_pdf001_S.jpg`–`p024_pdf013_S.jpg`) har kontrollerats visuellt** mot både `PP-OCRv6` och `CATMuS`. Därutöver har fyra högupplösta närbildsbeskärningar skapats och granskats för särskilt slitna eller avvikande ställen (`Fautori Optimo` på `p002`, `indulgeatur` på `p004`, `ensualem` på `p010` samt not `F-N04` på `p022`).

Noterbart om `disagreement_report.json`: rapporten anger totalt 316 ord-oenigheter, men dess detaljerade lista avbryts vid `p016_pdf009_L`. Därför har en fullständig egen ordjämförelse mellan `dual_ocr/ppocrv6/*.txt` och `dual_ocr/catmus/*.txt` körts över alla 24 sidor (inklusive `p017`–`p024`), följd av visuell bildkontroll av samtliga sidor.

### Bildstruktur och datering (verifierad mot titelbladet)

| Sid-ID | Tryckt sida | Innehåll | Kontrollnivå |
|---|---|---|---|
| `p001_pdf001_S` | Titelblad | Full titel, preses, respondent, disputationsdatum 6 juni 1798, Åbo, Frenckells tryckeri. Handskrift/stämpel `Gadolin` (t.v.) och blyerts `3` (t.h.). | Full bildkontroll |
| `p002_pdf002_L` | Onumrerad | Latinsk dedikation till prosten Anders Gadolin (Bjärnå, Finby, Öfverby), undertecknad `CAROLUS HENRICUS FORSMAN` (enkelt `s`). | Full bildkontroll + närbild |
| `p003_pdf002_R` | [1] | § 1 (början) samt not `F-N01` (`*`) om Kants *Grundläggning til Metaphysiken för seder*, *Läsning i blandade ämnen* nr 2–3 och Boëthius i Silverstolpes *Litteratur-Tidning*. | Full bildkontroll |
| `p004_pdf003_L` | 2 | § 1 (slut) och § 2 (början). 16 kapade radslut återställda från vänstermarginalen i `p005_pdf003_R`. | Full bildkontroll + marginalkoll + närbild |
| `p005_pdf003_R` | 3 | § 2 (slut) och § 3 (början). | Full bildkontroll |
| `p006_pdf004_L` | 4 | § 3 (forts.) samt not `F-N02` (`*`) och början av not `F-N03` (`**`, med svenskt citat ur *Läsning i blandade ämnen* s. 129 och kommentar till s. 161). | Full bildkontroll |
| `p007_pdf004_R` | 5 | § 3 (slut), § 4 (början) samt fortsättning/slut på not `F-N03`. | Full bildkontroll |
| `p008_pdf005_L` | 6 | § 4 (slut: Helvétius) och § 5 (början). | Full bildkontroll |
| `p009_pdf005_R` | 7 | § 5 (forts.: sympatin, sinnlig vs förnuftsmässig välvilja, poeten vs filosofen). | Full bildkontroll |
| `p010_pdf006_L` | 8 | § 5 (slut) och § 6 (fantasins otillförlitlighet som moralgrund). | Full bildkontroll + närbild |
| `p011_pdf006_R` | 9 | § 7 (rubrik återställd) och § 8 (början: dygd och lycksalighet i erfarenheten). | Full bildkontroll |
| `p012_pdf007_L` | 10 | § 8 (slut), § 9 och § 10 (början). | Full bildkontroll |
| `p013_pdf007_R` | 11 | § 10 (slut) och § 11 (början: förnuftets skapande av fysisk och moralisk värld). | Full bildkontroll |
| `p014_pdf008_L` | 12 | § 11 (slut) och § 12 (början: hypotetisk fysisk ordning vs kategorisk moralprincip). | Full bildkontroll |
| `p015_pdf008_R` | 13 | § 12 (slut) och § 13 (början: ofrihet i lycksalighetssträvan). | Full bildkontroll |
| `p016_pdf009_L` | 14 | § 13 (forts.: Horatius-citat *Carm.* 1.1; regler för lycksalighet vs morallag). | Full bildkontroll |
| `p017_pdf009_R` | 15 | § 13 (slut) och § 14 (början: sinnevärld vs förnuftsvärld, rent praktiskt förnuft). | Full bildkontroll |
| `p018_pdf010_L` | 16 | § 14 (slut: guds- och frihetsbegreppet) och § 15 (början). | Full bildkontroll |
| `p019_pdf010_R` | 17 | § 15 (slut: praktiska förnuftets strävan mot absolut enhet) och § 16 (början). | Full bildkontroll |
| `p020_pdf011_L` | 18 | § 16 (slut: morallagens formulering utan undantag) och § 17 (början). | Full bildkontroll |
| `p021_pdf011_R` | 19 | § 17 (forts.: Paulus-allusion, moralisk skönhet, tallriksliknelsen). | Full bildkontroll |
| `p022_pdf012_L` | 20 | § 17 (slut), § 18 (början: `obligandi` vs `cognoscendi`) samt not `F-N04` (`*`, början). | Full bildkontroll + närbild |
| `p023_pdf012_R` | 21 | § 18 (forts.: formell vs materiell moral, människans dubbla natur) samt not `F-N04` (slut). | Full bildkontroll |
| `p024_pdf013_S` | 22 | § 18 (slut: molnstodsmetaforen) och § 19 (avslutning om överensstämmelse med det allmänna moraliska omdömet). Slutlinje. | Full bildkontroll |

**Datering och roller:** Titelbladet (`p001_pdf001_S`) bekräftar katalogposten i `catalog_meta.json`: preses är **Frans Mikael Franzén** (`FRANCISCO M. FRANZEN, Reg. Acad. Bibliothecario`), respondent är **Karl Henrik Forssman** (`CAROLUS HENRICUS FORSSMAN, V. D. M. Nylandus`, i dedikationen stavat `FORSMAN`), universitetet är **Kungliga akademien i Åbo**, disputationsdagen är **6 juni 1798** (`d. 6 Jun. 1798`) för magistergraden (`PRO GRADU`), och tryckeriet är **Frenckells** (`TYPIS FRENCKELLIANIS`). Fördelningen av den intellektuella författarinsatsen mellan preses och respondent kan inte avgöras enbart utifrån titelbladet.

---

## 3. Bedömning av varje steg

| Steg | Bedömning | Underlag och betydelse |
|---|---|---|
| Bildunderlag | Mycket god läsbarhet, ett snittfel | Skarp antikva och kursiv genom hela trycket; svagt genomslag och fuktfläckar i nedre ytterhörn påverkar inte brödtexten. Uppslagsdelningen skar dock igenom högerkanten på `p004_pdf003_L`, vilket kunde repareras helt tack vare att remsan syns på `p005_pdf003_R`. |
| PP-OCRv6 | Stark huvudmotor, men otillräcklig utan kontroll | Läser latinsk antikva och kursiv mycket väl och känner igen långt `ſ` (227 st). Missar dock paragraftecken (`§.` → `5.`), blandar ihop kustoder med fotnoter (`Qvamtio`), tappar `§. 7.` och ger kritiska enbokstavsfel (`hand`, `nee`, `prædicis`, `tellitur`, `cognostendi`, `landem`, `sovetur`). |
| CATMuS | Värdefull som kontrollmotor, svagare som ensam bas | Saknar långt `ſ` (0 st; återger det ofta som `f`, t.ex. `fensu`, `effe`, `funt`). Räddar ändå flera nyckelord där PP-OCRv6 föll (`haud`, `audemus`, `posse`, `laudem`, `nec`, `præditis`, `felicitatis`, `placet`, `minori`), men introducerar egna fel (`son` för `non`, `cedlitur` för `tollitur`). |
| Oenighetsmönster | Informativt men otillräckligt ensamt | Majoriteten av de 316 oenigheterna är `ſ`/`f`-växlingar och sidtals-/marginalbrus. Samtidigt förekom **gemensamma fel** där båda motorerna missade samma sak (kapade radslut på `p004`, `sensualiter`/`honestum` på `p009`, `unitatem` på `p013`), vilket bekräftar regeln att modell-enighet inte bevisar korrekthet. |
| Läsordning, noter och kustoder | Kräver manuell redigering | Två långa originalnoter (`F-N03` på s. 4–5 och `F-N04` på s. 20–21) löper över sidgräns. Utan manuell separation av brödtext, kustod och fotnot uppstod sammanblandningar (`ent(5)` på `p006` och `Qvamtio` på `p023`). |

---

## 4. Dokumenterade läsbeslut för flaggade osäkra ord

### 4.1 Exempel där OCR-fel annars hade ändrat filosofin eller logiken

1. **Förlorad tredje naturlag (`p004_pdf003_L`, § 2):** `PP-OCRv6` återgav `Tres omnino leges rerum naturam, qvam no / mus, regere videntur: vis Mechanica, sensus,` — där själva det tredje ledet **`ratio`** försvann i snittet! Med bildbelägg från vänstermarginalen i `p005_pdf003_R` återställs `vis Mechanica, sensus, ratio.` samt negationen `non hominum societatem, sed animalium` i § 1.
2. **Negation blev substantiv (`p006_pdf004_L`, § 3):** `PP-OCRv6` läste `ideam honesti definire hand potest`. Bilden (och CATMuS) visar tydligt **`haud`** ("kan alls inte definiera idén om det moraliskt goda"). Utan rättelse vänds författarens kritik av samvetets vittnesbörd som självständig moralgrund.
3. **Förlorad antites mellan poet och filosof (`p009_pdf005_R`–`p010_pdf006_L`, § 5):** `PP-OCRv6` tappade slutet på två rader och gav `poëtam fere fen / liter benevolum, philosophum autem rationaliter / nestum`. Bilden visar **`poëtam fere sensualiter benevolum, philosophum autem rationaliter honestum`** — en central illustration av skillnaden mellan sinnlig välvilja (fantasi) och förnuftsmässig rättskaffenhet (abstraktion).
4. **Begåvning vs moraliskt beröm (`p010_pdf006_L`, § 6):** `PP-OCRv6` hade `ingenii landem`. Bilden visar **`laudem`** ("dess beröm/förtjänst liksom snillets är snarare en lycklig naturgåva än ett bestämt moraliskt mål").
5. **Upphävandet av förnuftet (`p019_pdf010_R`, § 15):** `PP-OCRv6` läste `etiam ratio tellitur` och `CATMuS` `cedlitur`. Bilden visar **`tollitur`** ("absolut nödvändig, eftersom även förnuftet upphävs om den upphävs").
6. **Det kategoriska imperativets adressater (`p020_pdf011_L`, § 16):** `PP-OCRv6` läste `omnibus ratione prædicis entibus`. Bilden visar **`præditis`** ("alla förnuftsbegåvade väsen").
7. **Kunskapsgrund kontra förpliktelsegrund (`p022_pdf012_L`, § 18):** `PP-OCRv6` läste `cognostendi` och `CATMuS` `cognosrendi`. Bilden visar **`cognoscendi`** — hälften av avhandlingens sammanfattande huvuddistinktion mellan `obligandi principium` och `cognoscendi principium`.
8. **Kustod sammansmält med fotnot (`p023_pdf012_R`, not `F-N04`):** `PP-OCRv6` skapade `Qvamtio hominibus`, vilket dolde subjektet **`ratio`** (`Deinde autem ra- / tio hominibus ... legem fert`) i avhandlingens viktiga distinktion mellan rättvisans plikter (`justum`) och medmänsklighetens plikter (`officia humanitatis`).

### 4.2 Sammanfattande tabell över sidvisa läsbeslut

Fullständig maskinläsbar redovisning finns i `13_Franzen_1798_De_principio_officiorum_lasbeslut_v0.1.json` (24 poster).

| Sida | PP-OCRv6 | CATMuS | Fastställd bildläsning | Betydelse |
|---|---|---|---|---|
| `p001` | `PRÆESIDE`, `BRO GRADU`, `Gadolin`, `лоя` | `cesoispecimen`, `fao phios`, `biblietbecario` | `PRÆSIDE`, `PRO GRADU`, `ABOÆ` (utan märkning/genomslag) | Exakt titel, akademisk roll och datering (6 juni 1798) |
| `p002` | `ANDREE`, `Fautori` | `ANDREAE`, `Feutori`, `uolait dbuit` | `ANDREÆ GADOLIN`, `Fautori Optimo`, `voluit, debuit` | Korrekt dedikation till Anders Gadolin |
| `p003` | `5. 1.`, `Metapbysiken`, `occursentem`, `Boëtbii`, `principie`, `Svoarum`, `legencam` | `s i`, `grundiaggning`, `cet`, `principio`, `sue arum`, `legenuam` | `§. 1.`, `Metaphysiken`, `occurrentem`, `Boëthii`, `principio`, `Svecarum`, `legendam` | Korrekt kontextnot (`F-N01`) om svensk Kant-reception |
| `p004` | 16 kapade radslut (`va/lante`, `non/minum`, saknat `ratio`, `indulgeatar`) | `stituendo`, `sempe`, `indulgearar i`, `8 mechaniea` | Alla 16 radslut återställda via `p005`-marginalen (`vacillante`, `hominum`, `ratio.`, `indulgeatur`) | Räddar § 1–2 från allvarlig stympning |
| `p005` | `5.3.`, `Metaphy-sica` | `seilicet`, `eum`, `Metaplyficae` | `§. 3.`, `scilicet`, `cum`, `Metaphy-sicæ` | Bevarar korrelatet `cum ... tum` och genitivformen |
| `p006` | `andemus`, `posle`, `hand`, `ent(5)`, `fielfua` | `audemus`, `posse`, `haud`, `eul e`, `sielfua` | `audemus`, `posse`, `haud`, `(*)`, `sjelfva` | Räddar kritisk negation `haud` och svenskt citat |
| `p007` | `adhue`, `moratem`, `abfoNutum`, `exeitati` | `adhuc`, `moralem`, `abfo4 utum`, `hypothelin` | `adhuc`, `moralem`, `absolutum`, `excitati`, `Hypothesin` | Säkrar centrala termer i § 4 och not `F-N03` |
| `p008` | `else`, `5.5.` | `esse`, `s 5` | `esse`, `§. 5.` | Korrekt kopula i Helvétius-referatet |
| `p009` | `stirpemtillam`, `lensum`, `fen/liter`, `rationaliter` [saknar `ho-`] | `senfum`, `confondimusac`, `racionalite` | `stirpem illam`, `sensum`, `sensualiter`, `rationaliter ho-` | Räddar antitesen poet/filosof (`sensualiter`/`honestum`) |
| `p010` | `selicitatis`, `5.6`, `enfualem`, `landem` | `felicitatis`, `enfualem`, `laudem`, `rarins` | `felicitatis`, `§. 6.`, `ensualem [OSÄKER: F-P010-01]`, `laudem` | Rättar `laudem` och dokumenterar tryckfelet `ensualem` |
| `p011` | `suae / 1` [saknar `§. 7.`], `5.8.`, `absur-` | `fuae 9 s p`, `agnoseunt`, `abb sur` | `§. 7.`, `agnoscunt`, `§. 8.`, `ab-` | Återställer rubriken `§. 7.` och förhindrar stavelse-dubblering |
| `p012` | `furdius`, `5.9.`, `easus`, `nee` | `surdius`, `oceurrat eafus`, `nec` | `surdius`, `§. 9.`, `casus`, `nec` | Säkrar negationen `nec` och `occurrat casus` |
| `p013` | `unitanem`, `§. II.` | `unitaem`, `phusicum`, `chacs` | `unitatem`, `§. 11.`, `physicum`, `chaos` | Räddar kärnbegreppet `unitatem` |
| `p014` | `earent`, `5. 12.`, `fensihus`, `poslit` | `carent`, `s e`, `sensibus`, `possit` | `carent`, `§. 12.`, `sensibus`, `possit` | Säkrar `carent` och paragrafnumrering |
| `p015` | `raca`, `§. 13In`, `difeit` | `13 a`, `libesam`, `son`, `mittexe` | `rica`, `§. 13.`, `non`, `discit`, `mittere` | Säkrar `empirica` och negationen `non` |
| `p016` | `sovetur`, `supersluum`, `obtinende` | `dieat`, `mnouetur`, `obtinend e` | `dicat`, `movetur`, `superfluum`, `obtinendæ` | Rättar verbet `movetur` och `superfluum` |
| `p017` | `mineri`, `nisilatiori`, `qippe` | `minori`, `ompino`, `norio` | `minori`, `omnino`, `notio`, `nisi latiori` | Säkrar komparativen `minori` |
| `p018` | `5. 15.` | `qyae`, `ere-dimus`, `ma` | `qvæ`, `credimus`, `§. 15.` | Korrekt paragrafnumrering, borttagen skadad kustod |
| `p019` | `) 12 (`, `uni2/versali`, `tellitur` | `na 17 2`, `xribuit`, `cedlitur` | Tryckt s. 17, `universali`, `tollitur` | Räddar nyckelverbet `tollitur` |
| `p020` | `prædicis`, `seilicet`, `0-` | `sempe`, `praeditis`, `c17`, `fic` | `nempe`, `præditis`, `scilicet`, `§. 17.`, `sit` | Räddar `ratione præditis entibus` |
| `p021` | `hane`, `Cnempe` | `haee`, `pulehritudinem`, `hanc` | `hæc`, `pulchritudinem`, `hanc` | Säkrar `hanc` och rensar arksignatur/kustod |
| `p022` | `sempe`, `cognostendi`, `boc age`, `desiniendum`, `Eumanitatis, qvani` | `mempe`, `cognosrendi`, `sit mit`, `raumanitatis` | `nempe`, `cognoscendi`, `hoc age`, `definiendum`, `humanitatis, qvam` | Räddar `cognoscendi principium` och not `F-N04` |
| `p023` | `places`, `esle`, `Qvamtio hominibus`, `fadere` | `placet`, `uectu`, `corum`, `nom`, `fae cere` | `placet`, `efectu`, `esse`, `[not:] tio hominibus`, `facere` | Löser `Qvamtio` → `ra-tio` och säkrar notens slut |
| `p024` | `aptillime` | `cxtollendi`, `afiud` | `extollendi`, `aptissime`, `aliud` | Säkrar superlativen `aptissime` |

---

## 5. Originalets sättfel samt kvarvarande öppna frågor

### 5.1 Tydligt läsliga tryckfel i 1798 års tryck (bevarade med redaktionell not)
Följande avvikelser är **100 % läsliga på faksimilet** och härrör från 1798 års sätteri (Frenckell), inte från OCR:
- `p003`: `insigium` (för `insignium`), `humamanæ` (`huma-manæ` för `humanæ`), `Recentionem` (för `Recensionem`), `in operis` (för `in opere`).
- `p004`: `auimalium` (upp-och-nedvänt `n` för `animalium`).
- `p008`: `tranlatio` (för `translatio`).
- `p010`: `educatioue` (upp-och-nedvänt `n` för `educatione`).
- `p013`: `distituta` (för `destituta`).
- `p014`: `huamanum` (för `humanarum`), `atttulimus` (tre `t`).
- `p017`: `nou` (upp-och-nedvänt `n` för `non`), `istuis` (för `istius`).
- `p021`: `experentia` (för `experientia`), `qvippæ` (för `qvippe`), `petellarum` (för `patellarum`).
- `p022`: `Valde tamen tamen` (dittografi).
- `p023`: `efectu` (för `effectu`), `ration s` (bortfallet/osynligt `i` i `rationis`).
- `p024`: `perfectum ... ideam` (kongruensfel för `perfectam`).

### 5.2 Kvarvarande öppna redaktionella frågor (`open_questions`: 5 st)
Inga olästa lakuner (`[OLÄST]`) kvarstår i brödtexten. Fem avgränsade redaktionella frågor förs vidare till översättnings- och eftergranskningssteget:
1. **`F-P001-01` (`p001_pdf001_S`):** Samlingsmärkningen `Gadolin` och blyertssiffran `3` på titelbladet är inte del av avhandlingens titeltext utan sannolikt band-/proveniensanteckningar.
2. **`F-P002-01` (`p001` / `p002`):** Respondentens efternamn stavas `FORSSMAN` på titelbladet men `FORSMAN` i dedikationen; svensk metadata bör använda *Karl Henrik Forssman* med en kort not om varianten.
3. **`F-P003-01` (`p003`, not `F-N01`):** Originalets förkortade hänvisningar (*Läsning i blandade ämnen* nr 2–3; *Ephemeridum Literarum Svecarum* utg. av Silfverstolpe) ska inte skrivas om tyst i källtexten utan vid behov kommenteras redaktionellt.
4. **`F-P010-01` (`p010`, § 6):** Tryckets `ensualem` saknar inledande `ſ` i tryckbilden (bekräftat i närbild); står markerat `[OSÄKER: F-P010-01]` i arbetsbasen och bör översättas som *sinnlig* med en kommentar om tryckets läsning.
5. **`F-P018-01` (`p018`, § 15):** Skadad/felaktig kustod (`no...`) nedtill t.h. på `p018` trots att `p019` inleds med `Qvid autem est`; inget textbortfall föreligger eftersom `§. 15` avslutar en fullständig sats.

---

## 6. Rekommendation inför Gemma-översättning

1. **Utgå uteslutande från den levererade arbetsbasen** (`13_Franzen_1798_De_principio_officiorum_arbetsbas_v0.1.txt` / inbäddad i `Gemma_underlag_v0.1.md`), inte från de råa OCR-filerna.
2. **Översätt i sammanhängande argumentblock** om cirka 300–600 ord så att invändningar, medgivanden och originalnoter (`F-N01`–`F-N04`, särskilt de sidöverskridande noterna `F-N03` och `F-N04`) hålls ihop.
3. **Följ termbanken konsekvent**, särskilt motsatsparen `honestum`/`utile`, `forma`/`materia`, `obligandi`/`cognoscendi principium`, `mundus physicus`/`mundus rationalis` samt `lex moralis`/`regulæ felicitatis`.
4. **Bevara det svenska originalcitatet** i not `F-N03` (`p006`) i dess 1798-stavning eller modernisera endast i läsutgåvan med tydlig redovisning i `svenska_kommenterad.md`, och bevara Horatius-verserna på `p016` som tydligt markerade citat.
