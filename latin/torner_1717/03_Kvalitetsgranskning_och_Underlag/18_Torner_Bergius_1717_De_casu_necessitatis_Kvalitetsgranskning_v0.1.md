# Fria Klassiker: kvalitetsgranskning av transkription och översättningsunderlag

## Törner / Bergius, *De casu necessitatis* (1717)

**Version:** 0.1 · **Datum:** 21 december 2026  
**Bedömt material:** samtliga 36 delade faksimilsidor (`pages_split/`), dual-OCR (`PP-OCRv6` och `CATMuS`), normaliserad/diplomatisk PP-OCR-text, oenighetsrapport (`disagreement_report.json` / `.md`) samt katalogmetadata (`catalog_meta.json`).  
**Status:** bildkontrollerad kvalitetsgranskning och preliminär arbetsbas för översättning. Ingen färdig kritisk utgåva eller oberoende mänskligt slutkollationerad referenstranskription.

## 1. Samlad bedömning

**Dual-OCR-underlaget för Törner/Bergius (1717) är betydligt renare än äldre enkelkörningar, men kan inte skickas direkt till översättning utan bildkontroll och redaktionell rengöring.** Den normaliserade teckenskillnaden mellan PP-OCRv6 och CATMuS är bara 1,65 % (8,05 % på ordnivå, 164 flaggade ord-oenigheter över 36 sidor). Ändå visar fullständig visuell kontroll mot samtliga 36 faksimilbilder att råtranskriptionen innehåller fel som ändrar centrala moralfilosofiska satser, stryker hela avsnittsrubriker och huvudtiteln, förvanskar grekiska facktermer och verser samt blandar samman kustoder med fotnoter.

Särskilt avslöjande är två typer av fel som enbart automatisk oenighetsjämförelse inte fångar på egen hand:

- **Gemensamma bortfall där båda modellerna är eniga om fel:** huvudtitelns versaler `CASU NECESSITATIS` på titelbladet (`p001`), invokationen `I. N. J.` och träsnittsanfangen `I` i `IN actionibus` (`p005`), rubriken `Th. IV` (`p012`), flera anfanger (`Non`, `Quandoquidem`, `Nobis`, `Quam`, `Quare`, `Ardua`, `Μαψ’`), samt både PP-OCRv6:s och CATMuS felläsning `sinquæritur`/`finquaeritur` för tryckets `si quæritur` (`p021`).
- **Filosofiskt och juridiskt kritiska fel i svagt tryck och fraktur/grekiska:** på `p028` (s. 24) förvandlas `inhonestum non faciendum` ("det ohederliga ska inte göras") till `4 2 honestum` hos CATMuS och `ianonestum` hos PP-OCRv6; `damnum alteri` ("skada tillfogad annan") blir `donnum alteri` (liknande "gåva"); på `p019` (s. 15) gör CATMuS `actuum moralitate` till `aquum`; på `p021` (s. 17) tappar CATMuS helt den grekiska facktermen `αὐτοχειρίας` (självmord) och på `p036` förvanskar båda modellerna Magnus Borænius grekiska gratulationsdikt.

**Med den bildkontrollerade arbetsbasen (`v0.1`) som nu färdigställts är materialet redo för en första arbetsöversättning i Gemma 27B**, förutsatt att modellen använder arbetsbasen (inte rå-OCR), följer den verkspecifika termbanken och behåller de sex redovisade osäkerheterna öppna för slutgranskning.

## 2. Vad som har kontrollerats

Samtliga filer i arkivet har kontrollerats:

- `catalog_meta.json`: bibliografiska metadata och ämnesnotering.
- `pages_split/p001_pdf001_S.jpg`–`p036_pdf036_S.jpg`: **samtliga 36 faksimilsidor har inspekterats visuellt**, med kompletterande fullupplösta beskärningar för frakturnamn (`p002`), kursiv detalj (`p006`), tättryckta fotnoter (`p019`, `p020`) och den grekiska slutdikten (`p036`).
- `02_transcript/dual_ocr/ppocrv6/*.txt` och `catmus/*.txt`: fullständig parvis jämförelse sida för sida.
- `02_transcript/disagreement_report.json` och `.md`: alla 164 flaggade ord-oenigheter har granskats och avgjorts mot faksimilet.
- `02_transcript/ppocrv6_normalized.txt` och `ppocrv6_diplomatic.txt`: kontrollerade mot bilderna för avsnittsgränser, noter, kustoder, arksignaturer och sidövergångar.

**Kontrollens gräns:** Alla 36 sidor har fått full visuell kontroll mot det medföljande faksimilet från Nationalbiblioteket i Finland (`digi.kansalliskirjasto.fi`). Arbetsbasen är trots detta en preliminär AI-granskad lästext; ingen oberoende mänsklig dubbelkollation och ingen jämförelse med andra bevarade exemplar av 1717 års tryck (t.ex. för de ryggbeskurna slutbokstäverna på `p036`) har utförts.

### Bildstruktur och datering (verifierad mot titelbladet)

Titelbladet (`p001_pdf001_S`) bekräftar: **Dissertatio Philosophica De CASU NECESSITATIS**, framlagd vid Uppsala universitet (*in Academ. Upsaliensi*) i Gustavianum (*In Audit. Gustav. Majori*) **den 15 april 1717** (*die 15 Aprilis ANNI MDCCXVII*) under presidium av **Mag. Fabianus Törner** (*Eloqv. Profess. Reg. & Ord.*) av respondenten **Andreas Bergius Andersson**, tryckt i Uppsala av **J. H. Werner** (*S:Æ R:Æ M:TIS & Upsal. Academiæ Typogr.*). Uppgifterna stämmer med `catalog_meta.json`. Som alltid vid 1700-talets akademiska disputationer avgör titelbladet inte ensamt hur det intellektuella författarskapet fördelades mellan preses och respondent.

| Sid-ID | Tryckt paginering | Innehåll |
|---|---|---|
| `p001_pdf001_S` | Onumrerad | Titelblad (inkl. invokationen `Q. E. F. Q. S.`, fraktur `TÖRNER`, datum 15 april 1717). |
| `p002_pdf002_S`–`p003_pdf003_S` | Onumrerade | Dedikationsadressater (domprost L. Rahm, fadern kyrkoherde A. Bergius i Askersund, J. Hoffman i Örebro, B. Råberg, lektorerna i Strängnäs, borgmästare H. Staaf samt rådmännen G. Christiernsson och A. Abrahamsson i Askersund). |
| `p004_pdf004_S` | Onumrerad | Latinskt dedikationsbrev, undertecknat `And. Bergius Andersson`. |
| `p005_pdf005_S` | Onumrerad [s. 1] | Invokation `I. N. J.`, `Thesis I.` med träsnittsanfang `I`. |
| `p006_pdf006_S`–`p008_pdf008_S` | s. 2–4 | Fortsättning `Thesis I.` (begreppsanalys av *casus* och *necessitas*), inledning av `Th. II.` på s. 4. |
| `p009_pdf009_S`–`p011_pdf011_S` | s. 5–7 | `Th. II.` (Hochstetter, Cicero, Pufendorf), `Th. III` på s. 7. |
| `p012_pdf012_S`–`p017_pdf017_S` | s. 8–13 | Avslutning `Th. III`, `Th. IV` (s. 8–13: gudomlig positiv lag, sabbat, skådebröd, Mackabéerna), början av `Th. V.` på s. 13. |
| `p018_pdf018_S`–`p022_pdf022_S` | s. 14–18 | `Th. V.` (naturlagen), `Th. VI.` (s. 15–18: mänskliga lagar, krigsplikt, `αὐτοχειρίας`), `Thesis VII.` på s. 18. |
| `p023_pdf023_S`–`p025_pdf025_S` | s. 19–21 | `Thesis VII.` (blandade handlingar), `Thesis VIII.` (s. 19–21: plikter mot Gud, moraliskt vs fysiskt ont), början av `Thesis IX.` på s. 21. |
| `p026_pdf026_S`–`p028_pdf028_S` | s. 22–24 | `Thesis IX.` (positiva vs negativa bud, Karneades planka), början av `Thesis X.` på s. 24. |
| `p029_pdf029_S`–`p032_pdf032_S` | s. 25–28 | `Thesis X.` (nödrätt till annans egendom: Grotius vs Pufendorf, Wernher om stöld), avslutning med `S. D. G.` och slutvinjett på s. 28. |
| `p033_pdf033_S`–`p034_pdf034_S` | Onumrerade | Gratulationsskrift 1 (latinsk prosa) av `ANDREAS Ståhle, O-Goth.` |
| `p035_pdf035_S` | Onumrerad | Gratulationsskrift 2 (latinsk hexameterdikt) av `JOH. Kiönsberg, O-Goth.` |
| `p036_pdf036_S` | Onumrerad | Gratulationsskrift 3 (grekisk fyraradig vers) av `MAG: BORÆNIU[S], O Goth.` |

Inga blanka sidor förekommer i arkivet; alla 36 bildfiler bär tryckt text.

## 3. Bedömning av varje steg

| Steg | Bedömning | Underlag och betydelse |
|---|---|---|
| Bildunderlag | Mycket gott, med lokala svagheter | Skarpa enkelsidor (`680×1068 px`). Svagare svärta i vänstermarginalen på `p028` och lätt beskuren ryggmarginal i högermarginalen på `p036` kräver manuell uppmärksamhet. |
| PP-OCRv6 | Stark bas för löpande antikva, svag på display/noter/grekiska | Bevarar långt `ſ` (56 förekomster) och har god läsning i vanlig brödtext, men missar stora rubriker (`CASU NECESSITATIS`, `I. N. J.`, `Th. IV`), anfanger, frakturnamn (`TÖRNER`, `RÅBERG`), slår ihop kustoder med fotnoter och förvanskar grekiskan. |
| CATMuS | Värdefull som kontrast, men sämre på långt `ſ` och fraktur | Har 0 bevarade `ſ` och förväxlar systematiskt `ſ` med `f` (`folem`, `fiue`, `fui`, `fine`, `confilio`). Ger ibland bättre ordavdelning (`quod minime`, `vi resisti`, `in civitate`, `crimine`), men introducerar grava sakfel (`4 2 honestum`, `aquum`) och tappar grekiskan. |
| Oenighetsmönster | Nyttig men inte tillräcklig indikator | Sidor med >=2,5 % teckenskillnad (`p036` 39,71 %, `p001` 6,81 %, `p028` 4,23 %, `p033` 3,73 %, `p002` 2,93 %) prickar de svåraste sidorna, men gemensamma bortfall på lågoenighetssidor (`p005`, `p012`, `p021`) visar att oenighetsrapporten inte kan ersätta bildkontroll. |
| Läsordning, kustoder och noter | Behövde full redaktionell rengöring | Samtliga 22 originalnoter (`T-N01`–`T-N22`) låg blandade med kustoder (`acca)`, `commu)`, `PraL.`, `repeli)`, `femm)`, `sæ0)`), saknade ibland tryckt notbokstav i foten (`d)`, `e)`, `f)`) eller återanvände bokstäver (`(s)`, `(t)` på `p030`). Allt har separerats och fått unika redaktionella ID. |

## 4. Dokumenterade läsbeslut med bildbelägg

Alla 164 ord-oenigheter i `disagreement_report.json` samt gemensamma OCR-bortfall har lösts mot faksimilbilderna och lagrats strukturerat i `18_Torner_Bergius_1717_De_casu_necessitatis_lasbeslut_v0.1.json`. Nedan följer ett urval av de viktigaste besluten, särskilt där ett rå-OCR-fel annars hade ändrat filosofin, logiken eller bibliografin.

### 4.1 Exempel där rå-OCR ändrar filosofin eller logiken

1. **`p028_pdf028_S` (s. 24, Th. IX): `inhonestum` blir `honestum` och `damnum` blir `donnum`**  
   Originalet sammanfattar att varje positivt bud virtuellt inrymmer ett negativt: *"ut honestum est faciendum, inhonestum non faciendum"* ("såsom det hedervärda ska göras, ska det ohederliga inte göras"). CATMuS läser `4 2 honestum`, vilket vänder satsen till en självmotsägelse ("det hedervärda ska inte göras"), medan PP-OCRv6 ger icke-ordet `ianonestum`. Tre rader längre ned läser PP-OCRv6 `donnum alteri` i stället för bildens **`damnum alteri`** ("skada tillfogad annan"), vilket riskerar sammanblandning med *donum* ("gåva") i själva utläggningen av förbudet *nemo lædendus*.
2. **`p019_pdf019_S` (s. 15, Th. V): `actuum` blir `aquum`**  
   I Wernher-citatet om kannibalism i yttersta hungersnöd står *"in definienda actuum moralitate"* ("vid bestämmandet av handlingars moralitet"). CATMuS läser `fmnienda aquum`, vilket leder tanken mot *æquum* ("det skäliga") i stället för **handlingars** moralitet.
3. **`p021_pdf021_S` (s. 17, Th. VI): `αὐτοχειρίας` och `si quæritur`**  
   Om sjökaptener som på uttrycklig order spränger sitt skepp i luften står *"Navarchi αὐτοχειρίας accusari non solent"* ("sjökaptener brukar inte anklagas för självmord"). CATMuS utelämnar den grekiska facktermen helt, så att brottet försvinner ur meningen. Sju rader ned läser båda OCR-modellerna `sinquæritur`/`finquaeritur`; bilden visar tydligt **`Rursus si quæritur`** ("Om man å andra sidan frågar"), med en bläckprick mellan `si` och `quæritur` som feltolkats som `n`.
4. **`p004_pdf004_S` (dedikationsbrev): `Non magno` och `Cultor`**  
   PP-OCRv6 tappar anfangen `N` (`On magno`), vilket berövar inledningsmeningen dess negation, och gör avslutningens **`Cultor humillimus`** ("ödmjukaste vördare/tjänare") till `Culter` ("kniv").
5. **`p006_pdf006_S` (s. 2, Th. I) och `p022_pdf022_S` (s. 18, Th. VII): `ob aliquid` och `nihil`**  
   I Chauvinus definition av *casus* visar beskärningen av `p006` tydligt **`in his, quæ ob aliquid geruntur`** ("i sådant som företas för något syftes skull"), inte PP-OCRv6:s `aliquia`. På `p022` i definitionen av ofrivilligt våld visar bilden **`ut nihil ad id conferat`** ("så att den som handlar eller lider inte bidrar med något"), inte PP-OCRv6:s `nibil`.

### 4.2 Översikt över centrala läsbeslut

| Sid-ID | PP-OCRv6 | CATMuS | Fastställd bildläsning | Betydelse |
|---|---|---|---|---|
| `p001_pdf001_S` | `E. F. Q S.`, saknar titel, `ABIAN RNER`, `S:ÆR:ÆM;Tig` | `qs`, `9 sg s`, `siaer ... tie` | `Q. E. F. Q. S.`, `CASU NECESSITATIS,`, `MAG. FABIANO TÖRNER,`, `S:Æ R:Æ M:TIS` | Återställer titel, preses och tryckarens kungliga titel. |
| `p002_pdf002_S` | `ARCHIPRÆEposiTo`, `Orebroensis`, `RABERG/` | `archipraeposiro`, `drebroensis`, `9isc26` | `ARCHIPRÆPOSITO`, `Örebroensis`, `RÅBERG,` | Korrekta svenska frakturnamn (Örebro, Bartholdus Råberg). |
| `p004_pdf004_S` | `On magno`, `adrationes`, `Culter` | `a et rationes`, `cultor humillimuand` | `Non magno`, `ad rationes`, `Cultor` | Återställer negation och korrekt avslutningsformel. |
| `p005_pdf005_S` | Saknar `I. N. J.`, `N actionibus` | Saknar `I. N. J.`, `noa` | `I. N. J.`, `Thesis I.`, `IN actionibus` | Återställer invokation och träsnittsanfang. |
| `p008_pdf008_S` | `Tb. II.`, `commu) 5 789.` | `folem`, `commu2 8 7t9` | `solem`, `Th. II.`, `[ORIGINALNOT T-N03 \| c)] § 789.` | Skiljer kustod från Rotenbergs fotnot. |
| `p012_pdf012_S` | `.` (saknar rubrik), `caium`, `falutis`, `PraL. 2.` | `fiue`, `praesumt`, `prael` | `Th. IV`, `casum`, `salutis`, `[ORIGINALNOT T-N05 \| e)] L. 2. c. 61. § 1.` | Återställer hela `Th. IV`-rubriken och centrala termer. |
| `p014_pdf014_S` | `Hochstett: b)`, `8) ... b) C. .p. 381.` | `perieulum`, `lp 301` | `Hochstett: h)`, `g) Lib: 2 cap 6. § 2.`, `h) C. l. p. 381.` | Rättar notbokstäver och sidnummer (381, inte 301). |
| `p015_pdf015_S` | `repeli) 2 Maccab 2.`, `Math 12. va.` | `fui`, `tue6`, `i2 p a` | `sui`, `i) 2 Maccab 2. v. 36.`, `k) Marc. 2: v. 27: Luc 6. v. 9. Math 12. v 2.` | Rättar Matteus-hänvisningen och skiljer kustod. |
| `p020_pdf020_S` | `uandoquidem`, `censervatione`, `sæ0) ... c.15` | `tandoquidem`, `sae2`, `1 pe` | `Quandoquidem`, `conservatione`, `o) Juris div. l. 2. c. 1;` | Rättar kausalkonjunktion och kapitel (`c. 1;`, inte `c. 15`). |
| `p021_pdf021_S` | `αυτοχειρlας`, `adgo`, `sinquæritur` | saknar grekiska, `ado`, `finquaeritur` | `αὐτοχειρίας`, `adeo`, `si quæritur` | Räddar grekisk fackterm och villkorssats. |
| `p028_pdf028_S` | `ianonestum`, `donnum`, `a jiris`, `anguitiis` | `4 2 honestum`, `datanumalteri`, `angultiis clandum` | `inhonestum`, `damnum`, `a juris`, `angustiis claudum` | Räddar hela moralfilosofiska utläggningen i Th. IX. |
| `p030_pdf030_S` | `(s) L.C.S.9. (1) I.o.S.6.` | `necesfitatis`, `discrimentacere` | `(s) L. c. §. 9.`, `(t) l. c. §. 6.` | Korrigerar återanvända fotnoter till Grotius/Pufendorf. |
| `p033_pdf033_S`–`p035_pdf035_S` | `Obis`, `uam`, `BERGe`, `vare`, `AC`, `Rdua`, `Kioͤnsberg` | `gtable`, `ioh rioneberg` | `Nobis`, `Quam`, `BERGI`, `Quare`, `Ad`, `Ardua`, `Ståhle`, `Kiönsberg` | Återställer anfanger och svenska författarnamn i gratulationerna. |
| `p036_pdf036_S` | `αψ ... ποικλόμητιν`, `πέπεωιτόκε, φῖλτάιε` | grov grekisk förvanskning | `Μαψ’ ὑγιεῖς βουλὰς ... ποικιλόμητιν·`, `φίλτατε Βέργε` (med `[OSÄKER]` för nött bokstav och ryggbeskärning) | Återställer grekiska epigrammet utan att gissa på nötta/beskurna tecken. |

## 5. Kvarvarande `[OSÄKER]`-frågor och rekommendation inför Gemma-översättning

Sex konkreta punkter kvarstår öppna för mänsklig slutkontroll och har markerats öppet i arbetsbasen och i `lasbeslut_v0.1.json`:

1. **`T-P36-01` (`p036_pdf036_S`):** Nött bokstav i rad 3 av Borænius grekiska dikt (`πέπ[OSÄKER]ωτό κε`, sannolikt `ρ` i *πέπρωτό κε*) samt tryckformen `τελέσαθαι` i rad 4 (utan andra sigma).
2. **`T-P36-02` (`p036_pdf036_S`):** Högermarginalen mot bokryggen beskär slutbokstäverna i `καλῶ[ς]`, `adfect[u]` och `BORÆNIU[S]`.
3. **`T-N05-KAP` (`p012_pdf012_S`):** Tryckt Pufendorf-hänvisning `L. 2. c. 61. § 1.` (sannolikt tryckfel i 1717 års tryck för `c. 6. § 1.`).
4. **`T-N08-REF` (`p014_pdf014_S`):** Förkortningen `C. l. p. 381.` (eller `C. 1. p. 381.`) till Hochstetters *Collegium Pufendorfianum*.
5. **`T-N09-BIB` (`p015_pdf015_S`):** Tryckt hänvisning `2 Maccab 2. v. 36.` (historiskt 1 Mack 2:36).
6. **`T-N12-KAP` (`p019_pdf019_S`):** Tryckt Grotius-hänvisning `l. 1. c. 48. § 7` (sannolikt tryckfel i 1717 års tryck för `l. 1. c. 4. § 7`).

Utöver dessa noteras tryckets sidövergångsdittografi `cona-` (`p031`) / `natus` (`p032`) för ordet `conatus`, samt 1700-talsformer som `simplicitur` (`p011`) och `riviviscere` (`p029`), som bevarats i arbetsbasen.

**Rekommendation inför Gemma-översättning:** Kör Gemma 27B direkt på `18_Torner_Bergius_1717_De_casu_necessitatis_Gemma_underlag_v0.1.md` i sammanhängande argumentationsblock (ca 300–600 källord, med teser, citat och originalnoter sammanhållna), leverera `svenska_textnara.md`, `svenska_lasutgava.md` och `svenska_kommenterad.md`, och låt alla sex öppna punkter följa med till den mänskliga slutgranskningen.
