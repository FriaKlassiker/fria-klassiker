# Fria Klassiker: kvalitetsgranskning av dual-OCR och faksimilkontroll

## Steuchius / Fougt, *Dissertatio philosophica de secta scholasticorum* (1714)

**Version:** 0.1 · **Datum:** 21 december 2026  
**Bedömt material:** 32 delade faksimilsidor (`pages_split/p001_pdf001_S.jpg`–`p032_pdf032_S.jpg`), dual-OCR från PP-OCRv6 och CATMuS, oenighetsrapport (`disagreement_report.json` och `.md`) samt `ppocrv6_normalized.txt` och `ppocrv6_diplomatic.txt`.  
**Status:** resultatgranskning och fullständig faksimilkontroll av samtliga 32 sidor (inklusive detaljbeskärningar av pappersskada, grekiska partier och tryckavvikelser). Preliminär AI-granskad arbetsbas, inte en färdig kritisk utgåva eller mänskligt slutkollationerad referenstext.

## 1. Samlad bedömning

**Dual-OCR-underlaget (PP-OCRv6 och CATMuS) för *De secta scholasticorum* håller generellt mycket god grundkvalitet i den latinska antikvatexten, men krävde systematisk faksimilkontroll innan det kunde användas som översättningsunderlag för Gemma.** Den normaliserade oenigheten mellan modellerna är låg (0,86 % på teckennivå, 4,57 % på ordnivå, 93 flaggade ord-oenigheter över 32 sidor). Trots detta avslöjade den visuella granskningen av samtliga 32 sidbilder både systematiska modellsvagheter och **16 allvarliga fel där båda OCR-modellerna gjorde samma fel** och därför inte flaggades i oenighetsrapporten.

De mest betydelsefulla korrigeringarna gäller:
- **Bortfall på titelbladet och i dedikationerna:** hela huvudtitelns rad `SECTA SCHO-`, inledningsformeln `Q. F. F. Q. S.`, preses initialer `MAG. JOANNE`, samt namn på adressater (`DN. JOANNI REFTELIO`, `DN. JOHANNI ÅHMAN`, `Årsilla`, `Biärtrå`, `Galtström`).
- **Uppslagsövergripande layout i dedikationen (`p002`–`p003`):** den avslutande dedikationsmeningen löper rad för rad över uppslagets rygg. En sida-för-sida-läsning ger osammanhängande brottstycken; i arbetsbasen har meningen sammanfogats korrekt.
- **Grekiska facktermer och citat:** samtliga grekiska ord (`ἐτυμολογίαν`, `πρώτως τὸ τῆς φωνῆς σημαινόμενον ἐξετάζειν`, `αἵρεσις ἀπὸ τοῦ αἱρεῖσθαι`, `τὰ μέσα`, `σχολὴ`, `Ὁμωνυμίαν`, `σύγχρονος`) var mer eller mindre skadade i OCR-texten.
- **Innehållsbärande ord i brödtexten:** särskilt det delade OCR-felet `supersus` i stället för **`supergressus`** (p020, s. 16, i Tribbechovius omdöme om Petrus Lombardus), `e naturæ` i stället för **`& naturæ`** (p013, s. 9, i Bacon-citatet) och `distrabit` i stället för **`distrahit`** (p027, s. 23, om nominalisternas förhållande till vetenskapen om tingen).
- **Fysisk pappersskada/lappning på blad A4 (`p011`–`p012`, s. 7–8):** en papperslagning på s. 7 täcker cirka 4–6 bokstäver mellan `tantum` och `scilicet`. Båda OCR-modellerna gissade skräptecken (`tantumi` / `tantumsis`). Stället har nu markerats öppet som `[OLÄST: SF-P11-01]` utan gissning.

**Slutsats inför nästa steg:** Den framtagna arbetsbasen (`arbetsbas_v0.1.txt`) är redo som granskningsbart översättningsunderlag för Gemma 27B, under förutsättning att de fem öppet markerade osäkerheterna (`SF-P11-01`, `SF-P06-01`, `SF-P20-01`, `SF-P29-01`, `SF-P29-02`) bevaras i översättningen och hanteras separat vid slutgranskning.

## 2. Vad som har kontrollerats

Samtliga filer i det uppackade arkivet har ingått i granskningen:
- `catalog_meta.json`: katalogmetadata mot verifierat titelblad.
- `pages_split/p001_pdf001_S.jpg`–`p032_pdf032_S.jpg`: **samtliga 32 sidbilder har granskats visuellt** mot transkriptionen.
- Fem detaljbeskärningar i full upplösning har gjorts med Python/PIL för att avgöra pappersskadan på `p011` och dess baksida på `p012`, de grekiska orden på `p006` och `p019`, samt tryckformen `Eccleham`/`sanctæ` på `p029`.
- `02_transcript/disagreement_report.json` & `.md`: samtliga 93 flaggade ord-oenigheter har lösts mot faksimilet.
- `02_transcript/dual_ocr/ppocrv6/*.txt` och `catmus/*.txt` samt `ppocrv6_normalized.txt`.

**Kontrollens gräns:** Alla 32 sidor har genomgått full visuell genomläsning av AI-granskaren med särskild detaljkontroll av titelblad, dedikationer, grekiska, citatgränser, egennamn, årtal, negationer och samtliga 93 flaggade oenigheter. Någon kollation mot ett annat bevarat tryckexemplar (t.ex. för att fylla luckan `SF-P11-01` på s. 7) eller mänsklig filologisk slutkollation har inte gjorts.

### Bildstruktur och datering

| Sid-ID | Tryckt sida | Innehåll |
|---|---|---|
| `p001_pdf001_S` | Onumrerad | Titelblad. |
| `p002_pdf002_S` | Onumrerad | Latinsk dedikation 1, vänstersida (Reftelius, Asp, Thelaus) + vänsterhalvan av gemensam slutmening. |
| `p003_pdf003_S` | Onumrerad | Latinsk dedikation 1, högersida (Åhman, Wallin, Hammar) + högerhalvan av gemensam slutmening, sign. `A. Fougt.` |
| `p004_pdf004_S` | Onumrerad | Latinsk dedikation 2 (Ericus Siöberg, Johannes Hamberg), sign. `A. F.` |
| `p005_pdf005_S` | [1] | Inledningsformel `D. D.`, `Thes. I.` med anfang-Q (`Quamvis`), arksignatur `A`. |
| `p006_pdf006_S`–`p008_pdf008_S` | 2–4 | Fortsättning av `Thes. I.` (etymologi och betydelser av *secta* och *Scholastici*); `Thes. II.` börjar på s. 4. |
| `p009_pdf009_S`–`p010_pdf010_S` | 5–6 | Fortsättning av `Thes. II.` (nybildade termer, Agrippa-citat); `Thes. III.` börjar på s. 6. |
| `p011_pdf011_S`–`p014_pdf014_S` | 7–10 | Fortsättning av `Thes. III.` (distinktioner, Tribbechovius, Bacon, lista över absurda skolastiska frågor). Papperslagning på s. 7–8. |
| `p015_pdf015_S` | 11 | `Thes. IV.` (sammanblandning av filosofi och Skrift, Erasmus-citat); `Thes. V.` börjar nedtill. |
| `p016_pdf016_S` | 12 | Fortsättning av `Thes. V.` (folkvandringstiden och lärdomens förfall); `Thes. VI.` börjar nedtill. |
| `p017_pdf017_S`–`p019_pdf019_S` | 13–15 | Fortsättning av `Thes. VI.` (tre perioder, Lombardus vs Abelardus vs Lanfrancus); `Thes. VII.` börjar på s. 15. |
| `p020_pdf020_S`–`p021_pdf021_S` | 16–17 | Fortsättning av `Thes. VII.` (Sentensböckerna, källor, efterföljare); `Thes. VIII.` börjar på s. 17. |
| `p022_pdf022_S`–`p024_pdf024_S` | 18–20 | Fortsättning av `Thes. VIII.` (andra åldern: Albertus Magnus, Thomas Aquinas, Bonaventura, Scotus, Occam); `Thes. IX.` börjar på s. 20. |
| `p025_pdf025_S`–`p028_pdf028_S` | 21–24 | Fortsättning av `Thes. IX.` (tredje åldern: Durandus, Luther, nominalister vs realister, universaliestriden); `Thes. X.` börjar på s. 24. |
| `p029_pdf029_S` | 25 | Fortsättning av `Thes. X.` (påvedömets roll, Gratianus, påveed); `Thes. XI.` börjar nedtill. |
| `p030_pdf030_S`–`p031_pdf031_S` | 26–27 | Fortsättning av `Thes. XI.` (arabernas förmedling, Scaliger, Grotius, balanserad slutvärdering, `S. D. G.`). |
| `p032_pdf032_S` | Onumrerad | Latinsk gratulationsdikt till Abrahamus Fougt, undertecknad `C. EDENIUS.` |

**Verifiering mot katalogmetadata (`catalog_meta.json`):** Titelbladet (`p001_pdf001_S`) bekräftar samtliga kataloguppgifter: preses **Mag. Johannes Steuchius** (*Log. & Metaphys. Prof. Reg. & Ord.*), respondent **Abrahamus Fougt, Angerm.** (Ångermanlänning), universitet **Kungliga akademien i Uppsala** (*In Audit. Gust. Majori*), disputationsdatum **18 juni 1714** (*die 18 Junii Anni MDCCXIV*), tryckare **Werner** (*UPSALIÆ, literis WERNERIANIS*). Liksom i andra svenska 1700-talsdisputationer avgör titelbladet inte ensamt hur den intellektuella författarinsatsen fördelades mellan preses och respondent. Inga blanka sidor förekommer i de 32 levererade bilderna.

## 3. Bedömning av varje steg

| Steg | Bedömning | Underlag och betydelse |
|---|---|---|
| Bildunderlag | Mycket gott, med en lokal pappersskada | Alla 32 sidor är skarpa, välkontrasterade enkelsidor utan kapade marginaler. Enda fysiska hindret är en papperslagning på blad A4 (`p011`–`p012`, s. 7–8), som gör ett ord på s. 7 oläsligt (`SF-P11-01`). |
| PP-OCRv6 | Stark bas för antikva, svag på stor stil, anfang, fraktur och grekiska | Läser löpande latinsk brödtext träffsäkert och registrerar långt `ſ` (104 st). Tappar däremot stora versaler (`SECTA SCHO-`, `DN. JOANNI`), ornamentala anfanger (`Q` på s. [1] och p032), grekiska (`Qμωwμίαν`, `oυyχρο Ø`) och förväxlar ibland långt `ſ` med `J`/`l` (`Jolitis`, `Jolida`, `singularilatio`) samt kursivt `h` med `b` (`Tbes`, `bumanam`, `distrabit`). |
| CATMuS | God komplementläsning i antikva, svag på fraktur och kursivt `ſ` | Fångar flera av PP-OCRv6:s misstag (`solitis`, `solida`, `singularisatio`, `futuræ`, `humanam`, `distrahit`, `familiæ`, `Clarissimum`). Har däremot systematiska problem med frakturstil i svenska egennamn (`squg`, `gtog`, `gorgsip`, `mrsilsa`, `samberge`) och förväxlar ofta långt `ſ` med `f` (`folutiones`, `facras`, `fummatus`, `fibi`, `conferuare`, `quaefito`). |
| Oenighetsmönster (Dual-OCR) | Nyttig men inte tillräcklig som ensam spärr | De 93 flaggade ord-oenigheterna fångar huvuddelen av ytliga fel, särskilt på de mest typografiskt blandade sidorna (`p001`–`p006`, `p032`). Men **16 väsentliga fel var gemensamma för båda modellerna** (bl.a. titelraden `SECTA SCHO-`, grekiskan och `supergressus` → `supersus` på s. 16). Enighet mellan två OCR-modeller är alltså inte bevis för korrekthet. |
| Läsordning, noter och paratext | Kräver manuell sammanslagning på `p002`–`p003` och rensning av kustoder | Dedikationens slutmening löper över uppslaget `p002`–`p003` och måste sammanfogas horisontellt. Trycket har inga fotnoter; alla källhänvisningar står inne i löptexten. Samtliga kustoder och arksignaturer (`A`–`A 5`, `B`–`B 2`, där `B 2` trycktes dubbelt på s. 19 och s. 21) har avlägsnats i arbetsbasen. |

## 4. Dokumenterade läsbeslut för lösta osäkra ord

Alla 93 flaggade oenigheter ur `disagreement_report.json` samt 16 delade OCR-fel har lösts mot faksimilet och lagrats i `17_Steuchius_Fougt_1714_De_secta_scholasticorum_lasbeslut_v0.1.json` (totalt **109 dokumenterade läsbeslut**). Nedan redovisas först de centrala urvalen i tabellform och därefter fem exempel där ett fel annars direkt hade ändrat filosofin, historiken eller begreppsstrukturen.

### Urval av centrala bildkontrollerade läsbeslut

| Sid-ID (tryckt s.) | PP-OCRv6 | CATMuS | Fastställd bildkontrollerad läsning | Betydelse |
|---|---|---|---|---|
| `p001_pdf001_S` (titel) | `F. F. Q. S.` / `D` / `LASTICORUM,` | `ff` / `D` / `LASTICORUM,` | `Q. F. F. Q. S.` / `de` / `SECTA SCHOLASTICORUM,` | Återställer hela huvudtiteln och inledningsformeln. |
| `p001_pdf001_S` (titel) | `iolitis` / `fougt` | `solitis` / `squg` | `solitis` / `FOUGT` | Rättar felaktigt `Jolitis` och bevarar respondentens frakturnamn. |
| `p002_pdf002_S` (ded. 1) | `A / REFTELIO` / `dicissituob` | `A / REFTELIO` / `uicissituob` | `DN. JOANNI REFTELIO` / `vicissitu-` (+ `dines` på p003) | Återställer förste adressaten och uppslagets sammanhängande mening. |
| `p003_pdf003_S` (ded. 1) | `1 / DHAN / AHMAN` / `mea` | `1 / DHAN / AHMAN` / `meae` | `DN. JOHANNI ÅHMAN/` / `meæ` | Återställer adressatens namn i fraktur och korrekt genitiv `meæ`. |
| `p004_pdf004_S` (ded. 2) | `Arsilla` / `Hamberg` | `mrsilsa` / `samberge` | `Årsilla` / `Hamberg/` | Tydligt fraktur-`Å` (Åsele) och svenskt efternamn. |
| `p005_pdf005_S` ([1]) | `Uamvis` / `eslet` | `Uamvis` / `eftet` | `D. D.` / `Quamvis` / `esset` | Återställer inledningsformel, anfang-Q och konjunktiven `esset`. |
| `p006_pdf006_S` (2) | `ἐξε]άζειν` / `oχολὴ` | `ἐξε]άζειν` / `oχολὴ` | `ἐξετάζειν [OSÄKER: SF-P06-01]` / `σχολὴ` | Återställer de grekiska nyckelorden i etymologin. |
| `p007_pdf007_S` (3) | `Qμωwμίαν` / `peNunt` | `Qμωwμίαν` / `peunt` | `Ὁμωνυμίαν` / `petunt` | Återställer termen för mångtydighet och verbet i Augustinus-citatet. |
| `p009_pdf009_S` (5) | `singularilatio` / `futura` | `singularisatio` / `futurae` | `singularisatio` / `futuræ` | Korrekt skolastisk term och feminin plural kongruent med `argutiæ`. |
| `p011_pdf011_S` (7) | `tantumi escilicet` | `tantumsis` | `tantum [OLÄST: SF-P11-01] scilicet` | Fysisk pappersskada/lappning; OCR-gissningar borttagna. |
| `p012_pdf012_S` (8) | `iquo` / `Jolida` | `eslliquo` / `solida` | `aliquo` / `solida` | Visuellt belagt i förstoring trots lagningens baksida; återställer Bacon-citatet. |
| `p013_pdf013_S` (9) | `e naturæ` / `radii` | `e naturæ` / `radit` | `& naturæ & temporis` / `radii` | Återställer Bacons dubbla `&` och vävskyttelmetaforen (`radii`). |
| `p019_pdf019_S` (15) | `oυyχρο Ø` / `memoriæ` | `oυyχρο Ø` / `memorie` | `σύγχρονος` / `memoriæ` | Tidigmodern grekisk `-ος`-ligatur läst i förstoring ('samtida'). |
| `p020_pdf020_S` (16) | `ſuper- / sus` | `super¬ / sus` | `supergressus` | Kritiskt delat OCR-fel korrigerat mot faksimilet. |
| `p027_pdf027_S` (23) | `distrabit` / `familia` | `distrahit` / `familiae` | `distrahit` / `familiæ` | Korrekt verb om nominalisterna och genitiv `peripateticæ familiæ`. |
| `p029_pdf029_S` (25) | `janctæ` / `Eccleham` | `lanctae` / `Eccleham` | `sanctæ` / `Eccleham [OSÄKER: SF-P29-01]` | Kursivt `ſanctæ` verifierat; tryckfelet `Eccleham` (för `Ecclesiam`) dokumenterat. |
| `p030_pdf030_S` (26) | `mathenatica` | `mathesnatica` | `mathematica` | Avstavningen `mathe- / matica` i Scaliger-citatet återställd. |
| `p032_pdf032_S` (dikt) | `Uid` / `Extingvig` | `hid` / `extingui` | `Quid` / `Extingvique` | Återställer diktens anfang-Q och enklitiska `-que`. |

### Konkreta exempel där OCR-fel hade ändrat filosofin eller argumentationen

1. **`supergressus` blev `supersus` (`p020_pdf020_S`, s. 16, Thes. VII):** I Tribbechovius omdöme om Petrus Lombardus står det att han *quæstionum & distinctionum Philosophicarum ambagibus simplicitatem fidei supergressus (Lombardus) difficilem reddidit Theologiam* — alltså att Lombardus genom filosofiska frågeställningars och distinktioners omvägar **gick utöver (överskred) trons enkelhet** och gjorde teologin svår. Både PP-OCRv6 och CATMuS tappade stavelsen `gres` vid radbytet och producerade det obefintliga ordet `supersus`. Utan faksimilkontroll riskerar en översättningsmodell att gissa ”övergjuten” (*superfusus*) eller ”upphöjd”, vilket förvanskar den lutherska kritiken av skolastikens metod.
2. **`distrahit` blev `distrabit` (`p027_pdf027_S`, s. 23, Thes. IX):** I Aventinus karaktäristik av realister och nominalister kontrasteras den äldre riktningen, som gör anspråk på *scientiam rerum* (kunskapen om tingen), mot den nyare, *quod eam distrahit* — som **splittrar eller löser upp** den. PP-OCRv6 läste kursivt `h` som `b` (`distrabit`), ett icke-ord som kunde leda till gissning i översättningen. CATMuS och faksimilet bekräftar `distrahit`.
3. **`& naturæ & temporis` blev `e naturæ & temporis` (`p013_pdf013_S`, s. 9, Thes. III):** I Francis Bacons berömda liknelse om skolastikerna som spindlar i klosterceller skriver originalet *historiam verò & naturæ & temporis maxima ex parte ignorantes* (”och i stor utsträckning okunniga om både naturens och tidens historia”). Båda OCR-körningarna läste det första kursiva `&`-tecknet som prepositionen `e` (”ur naturen och tiden”), vilket bryter Bacons klassiska tvådelning mellan naturhistoria och civil/mänsklig historia.
4. **Grekiska metodtermer i Thes. I och VII (`p006`, `p007`, `p019`):** Avhandlingen inleds med en medveten terminologisk grundläggning där `αἵρεσις` (val/riktning), `τὰ μέσα` (neutrala termer), `σχολὴ` (skola) och `Ὁμωνυμίαν` (mångtydighet) bär hela definitionen av vad en ”skolastiker” är. I OCR-texten blev `Ὁμωνυμίαν` till `Qμωwμίαν` och `σύγχρονος` (om Petrus Comestor som Lombardus samtida) till `oυyχρο Ø`, vilket gör nyckelpassager obegripliga eller inbjuder till hallucinerade översättningar.
5. **Pappersskada på s. 7 (`p011_pdf011_S`, Thes. III):** Mellan `tantum` och `scilicet` i satsen *quæ tamen distinctiones tantum [...] scilicet & omni sensu cassæ, erant* sitter en fysisk lagning som täcker 4–6 tecken. OCR-utdatan (`tantumi escilicet` / `tantumsis`) maskerar en fysisk textlucka som ett enkelt stavfel. Öppen markering som `[OLÄST: SF-P11-01]` förhindrar att Gemma hittar på ett adjektiv som om det stod i källan.

## 5. Kvarvarande `[OLÄST]`/`[OSÄKER]`-frågor och rekommendation inför Gemma-översättning

Fem avgränsade frågor kvarstår öppet markerade i arbetsbasen och i `lasbeslut_v0.1.json`:

1. **`SF-P11-01` (`[OLÄST]`, `p011_pdf011_S`, s. 7):** Fysisk pappersskada/lappning täcker ett ord (~4–6 tecken, sluttecken liknar `e`/`æ`) mellan `tantum` och `scilicet`. Behöver kollationeras mot ett annat bevarat exemplar av 1714 års tryck; får inte fyllas i genom gissning.
2. **`SF-P06-01` (`[OSÄKER]`, `p006_pdf006_S`, s. 2):** Den tryckta grekiska typen i Platon/Scaliger-citatet liknar `ἐξελάζειν` (troligen förväxlad typ `λ` för `τ`), medan den avsedda källtexten är `ἐξετάζειν` (”undersöka”).
3. **`SF-P20-01` (`[OSÄKER]`, `p020_pdf020_S`, s. 16):** Trycket har bokstavligen förkortningen `qn.` före `p. m. 143.` i Tribbechovius-hänvisningen — sannolikt förkortning för `quando` (”när”) eller sättningsfel för `qui` (”som”).
4. **`SF-P29-01` (`[OSÄKER]`, `p029_pdf029_S`, s. 25):** Trycket har bokstavligen kursivt `Eccleham` (tydligt `h` i förstoring) i stället för `Ecclesiam` i Gratianus-citatet.
5. **`SF-P29-02` (`[OSÄKER]`, `p029_pdf029_S`, s. 25):** `Thes. XI.` inleds bokstavligen med `Se ne quis` i stället för `Sed ne quis`.

Därutöver har smärre otvetydiga tryckfel i 1714 års sättning (`quornm` s. 6, `paucornm` s. 9, `Barsinonensen` s. 17, `spendorem` s. 20, `Ecelesiæ` och `superstionibus` s. 21, `coucinant` s. 23, `sententtiæ` s. 25) noterats redaktionellt i arbetsbasen utan att dölja källans faktiska tryckform.

**Rekommendation:** Gå vidare direkt till översättning i Gemma 27B med `17_Steuchius_Fougt_1714_De_secta_scholasticorum_Gemma_underlag_v0.1.md` som enda källunderlag. Säkerställ vid eftergranskning att de fem markerade osäkerheterna inte tyst har skrivits om till säker källtext, att skiljelinjen mellan författarrösten och de många inbäddade citaten (Agrippa, Tribbechovius, Bacon, Erasmus, Thomasius, Langius, Aventinus, Gratianus, Scaliger, Grotius) bevaras, samt att den balanserade vändningen i `Thes. XI.` inte plattas ut till vare sig ensidig polemik eller okritisk apologi.
