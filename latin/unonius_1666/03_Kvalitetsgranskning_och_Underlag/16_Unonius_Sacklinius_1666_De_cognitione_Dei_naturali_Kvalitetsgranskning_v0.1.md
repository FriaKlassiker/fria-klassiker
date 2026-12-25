# Fria Klassiker: kvalitetsgranskning av dual-OCR och källunderlag

## Unonius / Sacklinius, *Disputatio philosophica de cognitione Dei naturali* (1666)

**Version:** 0.1 · **Datum:** 21 december 2026  
**Bedömt material:** samtliga 12 delade faksimilsidor (`pages_split/*.jpg`), `catalog_meta.json`, dual-OCR-utdata (`ppocrv6` och `catmus`), `disagreement_report.json`/`.md` samt `ppocrv6_normalized.txt`/`ppocrv6_diplomatic.txt`.  
**Status:** preliminär AI-stödd käll- och transkriptionsgranskning med fullständig visuell bildkontroll av samtliga 12 sidor och 20 detaljbeskärningar. Ingen slutlig kritisk utgåva eller oberoende mänsklig filologisk kollation.

## 1. Samlad bedömning

**Dual-OCR-underlaget för *De cognitione Dei naturali* (1666) håller förvånansvärt hög grundkvalitet i vanlig antikvatext (1,02 % normaliserad teckenskillnad mellan PP-OCRv6 och CATMuS), men kan inte skickas obearbetat till översättning utan den bildkontrollerade arbetsbasen.** Anledningen är att båda OCR-motorerna samtidigt faller igenom på exakt de ställen som är mest känsliga för innebörd, bibliografi och citat: stora träsnittsinitialer, grekiska citat, titelbladets förkortningar och handskrivna marginalanteckningar samt vissa 1600-talstypografiska tryckfel.

Det allvarligaste fyndet är ett **delat OCR-fel som inte syns i oenighetsrapporten**: på `p011_pdf011_S` tappar både PP-OCRv6 och CATMuS den stora initialen `N` i Petrus Liunghs gratulationsdikt (`Nulla quidem mens est mortali in corpore vivens` → `Vlla quidem mens est...`). Därmed förvandlas diktens inledande negation ("Intet sinne i en dödlig kropp kan se Gud med full kunskap") till dess raka motsats. Detta bekräftar Fria Klassikers metodprincip att enighet mellan två OCR-system inte bevisar korrekthet.

Samtliga 92 flaggade ordoenigheter och 12 ytterligare delade OCR-fel har lösts mot faksimilbilderna och förts in i arbetsbasen (`arbetsbas_v0.1.txt`) och i det färdiga Gemma-underlaget (`Gemma_underlag_v0.1.md`). Sex genuint öppna eller redaktionellt anmärkningsvärda punkter (tre handskriftsanteckningar på titelbladet och tre grammatiskt/typografiskt avvikande tryckformer i brödtexten) lämnas öppet markerade med `[OSÄKER: ...]`.

**Rekommendation:** Verket är nu **klart för första svenska arbetsöversättning i Gemma 27B** med utgångspunkt i `Gemma_underlag_v0.1.md`, förutsatt att alla osäkerhetsmarkörer och källnoter behålls och att mänsklig eftergranskning genomförs före eventuell publicering.

## 2. Vad som har kontrollerats

Samtliga filer i det bifogade arkivet har kontrollerats:

- `catalog_meta.json`: kataloguppgifter jämförda mot titelbladet.
- `pages_split/p001_pdf001_S.jpg`–`p012_pdf012_S.jpg`: **samtliga 12 sidbilder har inspekterats visuellt i helsida**, kompletterat med **20 högupplösta detaljbeskärningar** av grekiska passager, titelbladets handskrifter, skadade typer och samtliga svårbedömda oenigheter.
- `02_transcript/dual_ocr/ppocrv6/*.txt` och `catmus/*.txt`: fullständig sida-för-sida-jämförelse.
- `02_transcript/disagreement_report.json` och `.md`: samtliga 92 listade ordoenigheter har granskats och avgjorts individuellt.
- `02_transcript/ppocrv6_normalized.txt` och `ppocrv6_diplomatic.txt`: kontrollerade mot bilderna; bl.a. konstaterades att den blanka baksidan `p002_pdf002_S` utelämnats i `ppocrv6_normalized.txt`.

### Bildstruktur och datering (verifierad mot titelbladet)

Avhandlingen är ett oktonärt/kvartotryck utan tryckt sidnumrering (endast arksignaturer `A`, `A 2`, `A 3`, `B` och kustoder).

| Sid-ID | Arksignatur / Kustod | Innehåll | Kontrollnivå |
|---|---|---|---|
| `p001_pdf001_S` | — | Titelblad med grekisk devis (`Σὺν Θεῷ`), akademiska roller, tryckort/tryckare samt tre samtida handskrivna marginalanteckningar. | Full bildkontroll + 3 detaljbeskärningar |
| `p002_pdf002_S` | — | Blank baksida till titelbladet (endast bläckgenomslag och fuktfläck; ingen tryckt text). | Full bildkontroll |
| `p003_pdf003_S` | `A` / `danum` | `THESIS, I.` (inledning, Aristoteles-citat med grekiska, Suarez, Sociniani, Flacius). | Full bildkontroll + 2 detaljbeskärningar |
| `p004_pdf004_S` | — / `ge-` | Thesis I forts.: Arg. I–VI (kausalitet, ändamål, världsordning, consensus gentium, samvete, hedniska vittnesbörd). | Full bildkontroll + 2 detaljbeskärningar |
| `p005_pdf005_S` | `A 2` / `enim` | Thesis I slut (Arg. VII med grekiskt Paulus-citat Rom. 1:19); `II.` (Gud kan inte definieras logiskt fullkomligt), Arg. I–II. | Full bildkontroll + 2 detaljbeskärningar |
| `p006_pdf006_S` | — / `IV.` | Thesis II slut (beskrivning som *spiritus infinitus*, Scheibler); `III.` (förnuftet lär att Gud är ande; Meisner). | Full bildkontroll + 2 detaljbeskärningar |
| `p007_pdf007_S` | `A 3` / `De-` | `IV.` (Guds oändlighet: väsen, handlingskraft, varaktighet; Plinius, Jacob Martini); rubrik till `V.`. | Full bildkontroll + 1 detaljbeskärning |
| `p008_pdf008_S` | — / `aut` | `V.` (ingen sammansättning i Gud: fem slag av sammansättning vederläggs); `VI.` (mångguderi strider mot rätt förnuft), Arg. I–II. | Full bildkontroll + 1 detaljbeskärning |
| `p009_pdf009_S` | — / `etiam` | Thesis VI slut (Aristoteles, Cicero, gränsdragning mot Treenigheten utan uppenbarelse; Petrus Lombardus, Augustinus, Meisner); `VII.` (Guds allvetande). | Full bildkontroll + 2 detaljbeskärningar |
| `p010_pdf010_S` | — / `omnia` | Thesis VII forts. (evig samtidighet, förutvetande utan att upphäva kontingens; Meisner); `VIII.` (Guds fullkomligt fria vilja). | Full bildkontroll + 2 detaljbeskärningar |
| `p011_pdf011_S` | `B` / `sed` | Thesis VIII slut (attributens identitet med väsendet, frihet vs naturnödvändighet, epilog/doxologi); början av Petrus Liunghs gratulationsdikt (`Nulla quidem mens...`). | Full bildkontroll + 2 detaljbeskärningar |
| `p012_pdf012_S` | — | Slut av Petrus Liunghs gratulationsdikt, signatur `PETRUS LIVNGH / Phil, Pract. Prof. Publ.` och slutvinjett (träsnitt). | Full bildkontroll + 1 detaljbeskärning |

**Datering och roller verifierade mot `p001_pdf001_S`:**

- **Preses:** `M. OLAI UNONII` (Olaus Unonius), professor i logik och metafysik vid Uppsala universitet.
- **Respondent:** `HENRICUS S. SACKLINIUS`, österbottning (`O-Bothn`), kunglig stipendiat (`Sæ. Ræ. Mtis. Alumnus`). Titelbladet ensamt avgör inte författarskapsfördelningen mellan preses och respondent.
- **Lärosäte och lokal:** Kungliga akademien i Uppsala (`Regia Academia Upsaliensi`), `In Auditor. Vet. Maj.` (Gustavianums gamla större auditorium).
- **Tryckt datum och handskriven ändring:** Trycket anger **`ad diem 21. Febr. horis consuetis, Anno M. DC. LXVI.`** (21 februari 1666). Omedelbart till höger om datumraden finns en samtida handskriven anteckning **`3 Martij`** (3 mars), vilket sannolikt anger ett uppskjutet disputationsdatum. Båda uppgifterna redovisas i underlaget med tydlig åtskillnad mellan tryck och handskrift.
- **Tryckare:** `HENRICUS CURIO, S. R. M. & Academiæ Upsaliensis Bibliopola`.

## 3. Bedömning av varje steg

| Steg | Bedömning | Underlag och betydelse |
|---|---|---|
| Bildunderlag | Mycket gott | Samtliga 12 sidor är skarpt skannade (~1058 × 1315 px) utan avskuren tryckt brödtext. En mindre bläckfläck täcker `to` i `Rectoremque` på `p012`, och ett par typer är svagt infärgade (`ex[i]sterent`, `na[t]urali`, `perfectionib[u]s`), men den tryckta texten är genomgående läsbar. |
| PP-OCRv6 | Bra grundlager i antikva, svagt på grekiska och initialer | Fångar 300 långa `ſ` (normaliserade i `ppocrv6_normalized.txt`) och klarar brödtextens latin väl. Missar dock initialerna `C` (`p003`), `N` (`p011`) och `V` (`p001`), förvanskar grekiskan (`Lυν θεω`, `Ver sin smb...`, `ocaτγωςὸνθεῦ`) och läser ibland `f`/`ſ` fel (`fuperat`, `sabricari`, `effe`) eller blandar in handskrift i titelbladet. |
| CATMuS | Bra komplement, något fler enstaka teckenfel i antikva | Normaliserar långt `ſ` direkt (0 förekomster) och räddar flera PP-OCRv6-fel (`determinet`, `fabricari`, `Deo`, `Meisn.`, `notissimæ`, `Multa`, `Spiritus`). Har dock fler egna bokstavsförväxlingar (`examiui`, `cautalitatem`, `oeus`, `genui`, `fit ablolute`, `COn69` för fraktur-`LIVNGH`) och delar samma blindhet för initialer och grekiska ligaturer. |
| Oenighetsrapport (`disagreement_report`) | Mycket användbar triagering, men inte heltäckande | Flaggar korrekt de två mest avvikande sidorna (`p001`: 5,77 % tecken / 18,82 % ord; `p012`: 4,93 % tecken / 21,28 % ord) samt 92 konkreta ordoenigheter. Fångar däremot inte de 12 delade felen där båda motorerna hade fel tillsammans — mest kritiskt `Vlla` i stället för `Nulla` på `p011`. |
| Läsordning, sidövergångar och noter | Ren struktur efter rensning | Avhandlingen har inga tryckta fotnoter eller marginalnoter; alla källhänvisningar (`Suaretz.`, `Meisn.`, `Lomb.`, `Scheibl.`, `Scalig.`, `Jacob. Mart.`) står löpande i brödtexten. Kustoder (`danum`, `ge-`, `enim`, `IV.`, `De-`, `aut`, `etiam`, `omnia`, `sed`) och arksignaturer (`A`, `A 2`, `A 3`, `B`) förekommer i rå-OCR och har avlägsnats i arbetsbasen. |

## 4. Dokumenterade läsbeslut med bildbelägg

Alla 92 flaggade oenigheter och 12 delade OCR-fel (totalt **104 lösta poster**) redovisas fullständigt i `16_Unonius_Sacklinius_1666_De_cognitione_Dei_naturali_lasbeslut_v0.1.json`. Nedan lyfts först de **innehållsmässigt mest avgörande fallen** där okontrollerad OCR annars hade förvanskat filosofi, logik eller citat, följt av en översiktstabell över representativa läsbeslut.

### 4.1 Negationsbortfall som vänder diktens kunskapsteoretiska tes (`p011_pdf011_S`)

I början av professor Petrus Liunghs gratulationsdikt har originaltrycket en stor utskjutande initial `N` följd av kursivt `Vlla quidem mens est mortali in corpore vivens, / Plenâ quæ videat cognitione Deum:`. Både PP-OCRv6 och CATMuS tappar initialen `N` och ger `Vlla quidem mens est...`. Utan faksimilkontroll skulle dikten påstå att *något/varje* sinne i en dödlig kropp kan skåda Gud med full kunskap — raka motsatsen till både diktens och hela avhandlingens tes (jfr Thesis II om vår ändliga och ofullkomliga naturliga kunskap om Guds väsen).

### 4.2 Förlorade grekiska nyckelcitat (`p001`, `p003`, `p005`)

- **`p001_pdf001_S`:** Titelbladets devis `Σὺν Θεῷ` ("Med Gud") blev `Lυν θεω` i PP-OCRv6 och `Eùr Otis` i CATMuS.
- **`p003_pdf003_S`:** Thesis I grundar sin språkfilosofiska inledning på Aristoteles *De interpretatione* 1 (16a3): `Verba sint symbola τῶν ἐν τῇ ψυχῇ παθημάτων Meisn. Sect. 4. c. 8.` PP-OCRv6 förstörde både latinet och grekiskan (`Ver sin smb τῶν ἐν τῆψχῇ παθημάων .`) och tappade `Meisn.`. CATMuS räddade latinet men läste `δυχῆ παθημάιων`. Detaljbeskärningen bekräftar den exakta grekiska lydelsen.
- **`p005_pdf005_S`:** I Arg. VII citeras Paulus Rom. 1:19: `Illud autem vocat τὸ γνωστὸν τοῦ Θεοῦ, quod naturali mentis lumine de Deo cognoscere possunt homines.` På grund av 1600-talets grekiska ligaturer (stigma `ς` för `στ` och `ου`-ligatur) gav PP-OCRv6 `ocaτγωςὸνθεῦ` och CATMuS `uocat o` / `το γνωςοντθ Oεο͂`. Uttrycket *τὸ γνωστὸν τοῦ Θεοῦ* ("det som kan kännas om Gud") är det teologiska huvudbelägget mot socinianerna och Flacius.

### 4.3 Grammatiska och logiska förskjutningar i gudsbevisen (`p004`, `p006`, `p007`, `p009`)

- **`p004_pdf004_S` (Arg. II):** `idque determinet` (konjunktiv, CATMuS) vs `determiner` (PP-OCRv6). Bildkontrollen bekräftar `determinet`: det oberoende varandet är det mått som *bestämmer* vår yttersta längtan.
- **`p006_pdf006_S` (Thesis III):** `quod non sit absolutè perfectum` (PP-OCRv6) vs `fit ablolute` (CATMuS). Bildkontrollen bekräftar konjunktiv `sit` ("som inte vore absolut fullkomligt").
- **`p007_pdf007_S` (Thesis IV, Jacob Martini-citatet):** Båda OCR-motorerna missade nominativändelsen i `in Deo autem est ipsa essentia.` (`essentie` i PP-OCRv6, `essentiæ` i CATMuS). Bildkontrollen visar tydligt nominativ `essentia.`: i andra ting flödar handlingskraften (*Virtus*) ur väsendet, men i Gud *är* den själva väsendet.
- **`p009_pdf009_S` (Thesis VII, rubrik):** `Scientiam perfectissimam Ratio Deo attribuit.` PP-OCRv6 läste `Dec` i stället för `Deo`, vilket suddar ut tesens centrala objekt.

### 4.4 Urvalstabell över bildkontrollerade läsbeslut

| Sid-ID | PP-OCRv6 | CATMuS | Fastställd läsning (bildbelägg) | Betydelse för tolkning/översättning |
|---|---|---|---|---|
| `p001_pdf001_S` | `Lυν θεω` | `Eùr Otis` | `Σὺν Θεῷ` | Återställer titelbladets grekiska devis. |
| `p001_pdf001_S` | `examini sistie` | `examiui sistit` | `examini sistit` | Korrekt verb ("framlägger till offentlig prövning"). |
| `p001_pdf001_S` | `s r mus` | `sae ra mtis` | `Sæ. Ræ. Mtis.` | Korrekt kunglig stipendiattitel (*Alumnus*). |
| `p001_pdf001_S` | `3 martr` | `y a` | `3 Martij` *(handskrift)* | Skiljer handskriven datumändring från tryckt 21 febr. |
| `p003_pdf003_S` | `Onsideratio` | `Onsideratio` | `Consideratio` | Återställer träsnittsinitialen `C`. |
| `p003_pdf003_S` | `Ver sin smb ...` | `... δυχῆ παθημάιων` | `Verba sint symbola τῶν ἐν τῇ ψυχῇ παθημάτων Meisn.` | Återställer Aristoteles-citatet och Meisner-hänvisningen. |
| `p004_pdf004_S` | `determiner` | `determinet` | `determinet` | Bevarar konjunktiven i ändamålsargumentet. |
| `p004_pdf004_S` | `panam` | `panam` | `pœnam` | Återställer "straff" i Cicero-citatet om samvetet. |
| `p005_pdf005_S` | `ocaτγωςὸνθεῦ` | `vocat το γνωςοντθ Oεο͂` | `vocat τὸ γνωστὸν τοῦ Θεοῦ` | Återställer Paulus-citatet (Rom. 1:19). |
| `p005_pdf005_S` | `perfectiombis` | `perfectiomb s` | `perfectionibus` | Rättar böjningsform i argumentet mot definition av Gud. |
| `p006_pdf006_S` | `sabricari` | `fabricari` | `fabricari` | Rättar f/ſ-förväxling i Meisner-citatet. |
| `p006_pdf006_S` | `sit absolute` | `fit ablolute` | `sit absolutè` | Bevarar konjunktiven i Thesis III. |
| `p007_pdf007_S` | `essentie` | `essentiæ` | `essentia` | Räddar nominativen ("är själva väsendet"). |
| `p008_pdf008_S` | `ulhil` | `nlhil` | `nihil` *(trycket: `nlhil`)* | Räddar negationen ("ska vi intet säga"). |
| `p009_pdf009_S` | `Dec` | `Deo` | `Deo` | Korrekt objekt i rubriken till Thesis VII. |
| `p010_pdf010_S` | `meiln` | `meisn` | `Meisn.` | Korrekt auktoritetsnamn (Balthasar Meisner). |
| `p011_pdf011_S` | `Vlla quidem mens` | `Vlla quidem mens` | `Nulla quidem mens` | Räddar avgörande negation i gratulationsdikten. |
| `p012_pdf012_S` | `signit oftenditur` | `fignit ostenditur` | `signis ostenditur` | Räddar "visas genom verkens underbara tecken". |
| `p012_pdf012_S` | `Recteremque sium` | `Recturemque suum` | `Rectoremque suum` | Räddar "besjunger sin styrare" trots bläckfläck. |
| `p012_pdf012_S` | `LIVNGH` | `COn69` | `PETRUS LIVNGH` | Bevarar författarnamnet i frakturversaler. |

## 5. Kvarvarande `[OSÄKER]`-frågor och originaltryckets egenheter

Inga genuint olästa (`[OLÄST]`) passager återstår i den tryckta brödtexten. Däremot kvarstår **6 dokumenterade öppna frågor** (`open_questions` i `lasbeslut_v0.1.json`), varav tre rör handskrifter på titelbladet och tre rör typografiska/grammatiska egenheter i 1666 års tryck:

1. **`U-P01-MS1` (`p001_pdf001_S`, nedre vänstra marginalen):** Handskriven siffer-/hyllanteckning (`62` eller `6 r`). Inte del av tryckt text; ska inte översättas som originaltext.
2. **`U-P01-MS2` (`p001_pdf001_S`, nedre högra marginalen):** Handskriven ägaranteckning (`Monsr: ...`) med svårläst och vid högerkanten delvis avskuret efternamn. Gissas inte.
3. **`U-P01-DATUM` (`p001_pdf001_S`, högra marginalen):** Tryckt datum `21. Febr.` 1666 mot samtida handskrivet `3 Martij`. Båda bör redovisas åtskilda i titelbladets återgivning/kommentar.
4. **`U-P06-MURATIO` (`p006_pdf006_S`, Thesis III, sista ordet):** Trycket har skadad typ eller tryckfel `muratio.` där sammanhanget otvetydigt avser `mutatio` ("förändring").
5. **`U-P07-QUA` (`p007_pdf007_S`, Thesis IV, Jacob Martini-citatet):** Trycket har kursivt `qua` (`Virtus Dei infinita, qua in aliis ab essentia fluit`), där syftningen på femininum `Virtus` grammatiskt kräver `quæ`.
6. **`U-P10-QUA` (`p010_pdf010_S`, Thesis VII, Meisner-citatet):** Trycket har kursivt `qua` (`Hæc autem sola rerum causa est, qua quia â præscientia sæpè sejuncta est`), där syftningen på femininum `voluntatem`/`Hæc` grammatiskt kräver `quæ`.

Dessutom innehåller originaltrycket ett sakligt internt hänvisningsfel på `p008_pdf008_S` (Thesis V, punkt IV): författaren skriver `sed hoc præstitum erat in thesi tertia`, fastän beviset att Gud saknar *genus* och *differentia* faktiskt står i **Thesis II** (`p005`–`p006`). Detta bevaras i källtexten med en redaktionell anmärkning så att översättaren inte rättar författaren i tysthet.

## 6. Rekommendation inför Gemma-översättning

1. **Använd `Gemma_underlag_v0.1.md` som enda källtext** för översättningskörningen i Gemma 27B; kör inte på `ppocrv6_normalized.txt` eller `catmus/*.txt`.
2. **Bevara de redaktionella avgränsningarna:** särskilj titelbladets tryckta uppgifter från de handskrivna marginalanteckningarna, håll isär avhandlingens egen röst från citerade auktoriteter (Aristoteles, Cicero, Suarez, Meisner, Petrus Lombardus, Scaliger, Scheibler, Jacob Martini, Paulus) och motståndare (Diagoras, socinianerna, Flacius, Plinius, dualistiska kättare), och översätt Petrus Liunghs gratulationsdikt som egen paratext.
3. **Kontrollera särskilt negationer och modaldistinktioner vid eftergranskning:** `Nulla quidem mens` (`p011`), `non tollat contingentiam` (`p010`), `non simul efficacem producendi voluntatem` (`p010`), `nunquam, sine peculiari Spiritus Sancti revelatione` (`p009`) samt `non ergo agit ex necessitate naturæ` (`p011`).
