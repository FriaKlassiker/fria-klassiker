# Fria Klassiker: kvalitetsgranskning av dual-OCR och faksimilkontroll

## Petrus Ullén / Daniel Georgii Helsingius, *De natura et constitutione metaphysicæ* (1739)

**Version:** 0.1 · **Datum:** 21 december 2026  
**Bedömt material:** `19_Ullen_Helsingius_1739_De_natura_constitutione_metaphysicae` — 52 delade sidbilder (`pages_split/*.jpg`), katalogmetadata (`catalog_meta.json`), dual-OCR-utdata (`ppocrv6`, `catmus`), `disagreement_report.json`/`.md` samt härledda transkriptionsfiler.  
**Status:** kvalitetsgranskning med bildbelägg samt preliminär, bildkontrollerad arbetsbas inför översättning med Gemma 27B. Ingen kritisk utgåva eller mänskligt slutgranskad referenstranskription.

## 1. Samlad bedömning

**Det levererade bildunderlaget är mycket välbevarat och dual-OCR-körningen håller ovanligt hög grundkvalitet (1,3 % teckenoenighet och 5,48 % ordoenighet över 52 sidor), men råtranskriptionen kunde inte skickas direkt till översättning utan riktad faksimilkontroll.** Flera av de återstående felen slog direkt mot textens logik och filosofiska innebörd — däribland tappade negationer (`non` → `Son`/`mon`), förvanskade grundbegrepp (`finitis` → `Siitis`/`mitis`, `generi` → `genesi`/`genei`, `inferiori` → `interiori`), en helt havererad huvudtes i § 23 (`Affectiones enti constanter insunt; modi contingenter`), förstörda grekiska citat från Aristoteles, Plutarchos och Platon samt en bortfallen originalfotnot.

Efter riktad faksimilkontroll av **37 av 52 sidor** — inklusive titelblad, dedikation, förord, samtliga högoenighetssidor, samtliga grekiska partier, samtliga filosofiskt eller logiskt känsliga oenigheter samt slutdikten — har **41 dokumenterade läsbeslut** fastställts och arbetats in i den kompletta arbetsbasen (`arbetsbas_v0.1.txt`). Endast **en öppen detaljfråga** kvarstår (`U-P01-01`: den handskrivna dagsiffran på titelbladet, sannolikt `14.` april).

**Arbetsbasen bedöms nu som redo som preliminärt översättningsunderlag för Gemma 27B**, under förutsättning att modellen följer verkets termbank, bevarar sidmarkörer och originalnoter samt respekterar den öppna osäkerhetsmarkeringen.

## 2. Vad som har kontrollerats

Samtliga filer i paketet har granskats:

- `catalog_meta.json`: kataloguppgifter från Nationalbiblioteket/Finna.
- `pages_split/p001_pdf001_S.jpg`–`p052_pdf052_S.jpg`: 52 enkelsidiga faksimilbilder.
- `02_transcript/dual_ocr/ppocrv6/*.txt` och `catmus/*.txt`: fullständig sida-för-sida-jämförelse över samtliga 52 sidor (inte enbart de 200 första oenigheterna i `disagreement_report.json`, som avbröts vid `p047_pdf047_S`).
- `02_transcript/disagreement_report.json` och `.md`.

**Kontrollens gräns:** 37 av 52 sidbilder har inspekterats visuellt i helbild (samt med högupplöst beskärning för titelbladets handskrivna datum): `p001–p006`, `p008–p013`, `p016–p017`, `p020–p031`, `p033–p037`, `p039`, `p041`, `p044`, `p046`, `p051–p052`. Övriga 15 sidor (`p007`, `p014–p015`, `p018–p019`, `p032`, `p038`, `p040`, `p042–p043`, `p045`, `p047–p050`) hade mycket låg oenighet mellan PP-OCRv6 och CATMuS (huvudsakligen sidhuvudsprydnader, `§.`/`S.` och enstaka `ſ`/`l`-skillnader) och har kontrollerats textkritiskt genom fullständig korsjämförelse av båda OCR-utdata och sidövergångar (kustoder/avstavningar). Gemensamma OCR-fel på dessa 15 sidor kan därför inte uteslutas med samma säkerhet som på de 37 bildkontrollerade sidorna.

### Bildstruktur och datering (verifierad mot titelbladet)

| Sid-ID | Tryckt paginering | Innehåll | Visuell bildkontroll |
| --- | --- | --- | --- |
| `p001_pdf001_S` | Onumrerad | Titelblad. *Dissertatio philosophica de natura et constitutione metaphysicæ*, preses Mag. Petrus Ullén, respondent Daniel Helsingius, Wiburgensis, Uppsala, d. 14. [handskrivet] april MDCCXXXIX (1739), apud Vid. b. Joh. Höjeri. | Ja (inkl. detaljbeskärning av datum) |
| `p002_pdf002_S`–`p003_pdf003_S` | Onumrerad | Latinsk dedikation till fadern Mag. Georgius Helsingius, domprost i Borgå stift, undertecknad Daniel Helsingius. | Ja (båda sidor) |
| `p004_pdf004_S` | Onumrerad | Onumrerat förord (*Reddenda mihi est ratio temporis...*) som anger indelningen i tre kapitel: *Historicum*, *Dogmaticum*, *Usuale*. | Ja |
| `p005_pdf005_S`–`p015_pdf015_S` | s. [1]–11 | **Caput Historicum**: metafysikens historia från Pythagoras och Platon via Aristoteles, skolastikerna, Timpler, Mirandulanus, Schilling, Breiger och Lange till nyare tänkare. Innehåller två originalfotnoter (`a)` på s. 2, `b)` på s. 5). | Ja på 8 av 11 sidor (`p005–p006`, `p008–p013`) |
| `p016_pdf016_S`–`p038_pdf038_S` | s. 12–34 | **Caput Dogmaticum**, §§ 1–36: möjlighet och motsägelse (§§ 1–3), *ens* och *ens reale/rationis/positivum/negativum/privativum* (§§ 4–9), vetenskapens objekt (§§ 10–19), tillräcklig grund, väsen, affektioner och modi (§§ 20–27), principer (*essendi*, *fiendi*, *cognoscendi*) och bevisning (§§ 28–36). | Ja på 19 av 23 sidor (`p016–p017`, `p020–p031`, `p033–p037`) |
| `p039_pdf039_S`–`p051_pdf051_S` | s. 35–47 | **Caput Usuale**, §§ 1–7, slutmarkering `TANTUM.`: metafysikens nytta, det allmänna varandebegreppet och *dictum de omni et nullo* (§ 1), väsendets nödvändighet och Guds intellekt kontra vilja (§§ 2–3), principen om tillräcklig grund och kritik av *qualitates occultæ* (§§ 4–6), samt kritik av Spinozas sammanblandning av *modi* och *affectiones* (§ 7). | Ja på 5 av 13 sidor (`p039`, `p041`, `p044`, `p046`, `p051`) |
| `p052_pdf052_S` | Onumrerad | Latinsk gratulationsdikt (`AUCTORI,`) på elegiskt distikon, undertecknad `JACOBUS KROOK.` | Ja |

Kataloguppgifterna i `catalog_meta.json` stämmer med titelbladet (`1739`, Uppsala universitet, Petrus Ullén som preses, Daniel Helsingius som respondent). Trycket innehåller inga blanka baksidor; samtliga 52 bilder bär tryckt text. Fördelningen av det intellektuella författarskapet mellan preses och respondent kan inte avgöras enbart utifrån titelbladet.

## 3. Bedömning av varje steg

| Steg | Bedömning | Underlag och betydelse |
| --- | --- | --- |
| Bildunderlag | Mycket gott | Skarpa, jämnt belysta enkelsidor (1280×1505 px, p051–p052 ca 1095×1380 px). Enda fysiska skadan som påverkar läsbarheten är en papperslagning/nötning överst på `p002_pdf002_S` (som ändå går att läsa säkert). |
| PP-OCRv6 | Stark bas för latinsk antikva, svag på grekiska och anfanger | Bevarar långt `ſ` (477 belägg), läser `§.` betydligt bättre än CATMuS (men skriver ibland `Ø.`, `5.` eller `9.`), missar genomgående stora anfanger (`Eddenda`, `Aput`, `D`, `Etaphysices`, `Ecordatio`, `TELSINGI`) och havererar på polytonisk grekiska samt enstaka kursivrader. |
| CATMuS | Värdefull sekundär kontroll, systematiskt svag på `§.` och ornament | Läser ibland rätt där PP-OCRv6 har `ſ`/`l`-fel (`subit`, `sæpius`, `Pneumaticæ`, `animæ`, `inferiori`, `Aura`, `fœdere`), men gör konsekvent `§.` till `S.` och förvandlar sidhuvudsprydnaderna `) o (` till brussträngar. |
| Oenighetsrapport (`disagreement_report.json`) | Användbar som startpunkt, men trunkerad | Flaggar de största avvikelserna korrekt, men `word_disagreements` kapades vid 200 av 232 poster (och slutade vid `p047`). Fullständig egen korsjämförelse av alla 52 sidor krävdes för att fånga `p048–p052`. |
| Gemensamma OCR-fel | Kräver aktiv vaksamhet | På minst sju ställen gjorde **båda** motorerna fel samtidigt (bl.a. `p003` `eo`, `p020` `nullum aliud esse`, `p022` `generi`, `p030` § 23-tesen, `p033` `non`, `p044` `finitis` samt alla kapitelanfanger). Enighet mellan två OCR-system är alltså inte bevis på korrekthet. |
| Läsordning, noter och paratext | Korrigerat i arbetsbasen | Två originalfotnoter (`a)` på `p006`, `b)` på `p009`) har säkrats och markerats separat; kustoder, sidhuvuden och arksignaturer (`A`–`F 2`, som ibland trängt in i ord som `rectan3` och `maE2 gni`) har rensats ut. |

## 4. Dokumenterade läsbeslut för flaggade osäkra ord

Nedan redovisas de viktigaste bildkontrollerade läsbesluten (samtliga 41 dokumenterade beslut finns strukturerat i `19_Ullen_Helsingius_1739_De_natura_constitutione_metaphysicae_lasbeslut_v0.1.json`).

| Sid-ID | PP-OCRv6 | CATMuS | Fastställd bildkontrollerad läsning | Betydelse för innebörden |
| --- | --- | --- | --- | --- |
| `p001` | `METATATSIGAE,` | `MEΡΑTIIIOICIES` | `METAPHYSICÆ;` | Återställer verkets titel på titelbladet. |
| `p002` | `jubit` / `luerit,` | `subit` / `Iuerit,` | `subit` / `fuerit,` | Korrekta verb i dedikationen till fadern Georgius Helsingius. |
| `p003` | `es tamen nomine` | `ce tamen nomine` | `eo tamen nomine` | Båda OCR missade `eo` ('av det skälet'). |
| `p004` | `Eddenda` / `læpius` | `Eddenda` / `sæpius` | `Reddenda` / `sæpius` | Återställer anfang `R` och korrekt adverb i förordet. |
| `p006` | `ῶν μεὰ lὰ φυσικὰ` m.fl. | `loν uelà là Oυσιὰ` m.fl. | `τῶν μετὰ τὰ Φυσικὰ, scilicet βιβλία.` + fullständigt Plutarchoscitat | Återställer grekiskan (1700-talets `τ`-ligatur lurade båda OCR-motorerna) och not `a) In Vita Alexandri Magni p. 668.` |
| `p008` | `Ουσίαι δὲ γρεῖς... οῖς ἐφ ένὸς` | `Oυσίαι dὲ τρετσ... Joĩt ἀd' ἐνdς` | `Οὐσίαι δὲ τρεῖς...` + `τὰ πρὸς ἓν` + `τοῖς ἀφ’ ἑνὸς` | Återställer Aristoteles *Metafysiken* XII.1 och facktermerna för analogi (*ab uno*), avgörande för hela Caput Historicum. |
| `p009` | `10. A3` | `1°. A 2` | `[ORIGINALNOT U-N02 \| tryckt b)] p. m. 10.` | Återställer den helt tappade fotnoten till Tribbechovius. |
| `p020` | `nulram anae else` | `nuldat ele` | `nullum aliud esse` | Återställer kärnsatsen om *entia rationis*: de har inget annat vara än att tänkas. |
| `p021` | `in το non-esse` | `in ro non-esse` | `in τῷ non-esse` | Återställer den grekiska dativartikeln i definitionen av *ens negativum*. |
| `p022` | `genesi & basi` | `genei & basi` | `generi & basi` | Återställer tesen att allt i en disciplin underordnas objektet såsom sitt släkte (*genus*) och sin grundval. |
| `p023` | `ανφαικέν.` | `ἀνλφαλμέν.` | `ἀντιφατικόν.` | Återställer termen 'självmotsägande' i § 14. |
| `p024` | `cegito,` / `αανοοr...` / `simia` | `rogito,` / `ἀδιανοιιον...` / `simie` | `cogito,` / `ἀδιανόητον καὶ ἄῤῥητον καὶ ἄφθεγκτον καὶ ἄλογον.` / `ἀκυρολογίαν` / `simiæ` | Återställer Claubergs argument, Platons *Sofisten* 238c10 och Calovius uttryck *simiæ entium*. |
| `p025` | `petentia sit` | `potentia fit` | `potentia sit` | Fastställer rätt ord och verb (*sit*, inte *fit*) i frågan om *ens in potentia*. |
| `p028` | `Stalie` | `Stalio` | `Stalio` | Bevarar hänvisningen till metafysikern Daniel Stahl. |
| `p030` | `hen casecanenlso.` | `Pran cuo. S.` | `Affectiones enti constanter insunt; modi contingenter.` | Återställer den helt havererade kursiverade huvudtesen i § 23. |
| `p031` | `(§. 21.)` | `(S. 11.)` | `(§. 21.)` | Bevarar korrekt intern hänvisning till väsendets definition. |
| `p033` | `solitarie Son convertitur` | `solitarie mon convertitur` | `solitarie non convertitur` | Återställer kritisk negation i definitionen av disjunktiva affektioner. |
| `p041` | `generi denique interiori` | `generi denique Inferiori` | `generi denique inferiori` | Bevarar kontrasten *lägre släkte* vs *högre släkte* (inte 'inre släkte'). |
| `p044` | `de entibus Siitis tantum.` | `de entibus mitis tantum.` | `de entibus finitis tantum.` | Återställer avgränsningen till *ändliga* varande ting (till skillnad från Gud). |
| `p051` | `(§. 23.),` | `(S. 27.),` | `(§. 23.),` | Bevarar rätt korshänvisning i avhandlingens avslutande Spinoza-kritik. |
| `p052` | `fodere` / `Mura,` / `KKOOK.` | `cras.` / `Aura,` / `RXCOR` | `fœdere` / `eras.` / `Aura,` / `Sala` / `JACOBUS KROOK.` | Återställer gratulationsdiktens innebörd, flodnamnen Aura (Åbo) och Sala (Uppsala) samt författarnamnet. |

### Konkreta exempel där OCR-fel annars hade ändrat filosofin eller logiken

1. **Tappad negation i § 27 (`p033_pdf033_S`, tryckt s. 29):** I utredningen av *affectiones unitæ* kontra *affectiones disjunctæ* skriver texten om jämlikhet (*æqualitas*) hos kvantiteter: `cum subjecto suo solitarie non convertitur` ("konverteras inte ensamt med sitt subjekt"). Båda OCR-motorerna korrumperade `non` (`Son` respektive `mon`), vilket utan bildkontroll skulle ha vänt på själva kriteriet för disjunktiva affektioner.
2. **Havererad huvudtes i § 23 (`p030_pdf030_S`, tryckt s. 26):** Avhandlingens centrala sats om skillnaden mellan väsensföljande egenskaper och tillfälliga bestämningar — `Affectiones enti constanter insunt; modi contingenter` — blev till oläsligt skräp i båda OCR-körningarna (`hen casecanenlso.` respektive `Pran cuo. S.`). Samma tes åberopas sedan som bevisgrund mot Spinoza på avhandlingens allra sista brödtextsida (`p051`, Caput Usuale § 7).
3. **Ändliga varande ting (`finitis`) blir oläsligt eller "milda" (`mitis`) (`p044_pdf044_S`, tryckt s. 40):** I Caput Usuale § 3 visar texten att existensen inte kan härledas *a priori* ur möjligheten för ändliga ting, men väl för Gud vars väsen innesluter existensen: `Valet igitur id ipsum de entibus finitis tantum.` Radavstavningen `fi- / nitis` fick PP-OCRv6 att skriva `Siitis` och CATMuS att skriva `mitis`. Utan bildkontroll försvinner avgränsningen mellan Gud och skapade ting.
4. **Lägre släkte (`inferiori`) blir inre släkte (`interiori`) (`p041_pdf041_S`, tryckt s. 37):** I argumentet utifrån *dictum de omni et nullo* i Caput Usuale § 1 står `generi denique inferiori insunt determinationes, quæ classem constituunt generis superioris`. PP-OCRv6:s `interiori` bryter den hierarkiska motsatsen mellan *genus inferius* och *genus superius*.

## 5. Kvarvarande `[OLÄST]`/`[OSÄKER]`-frågor och rekommendation inför Gemma-översättning

Endast en öppen markering kvarstår i arbetsbasen:

- **`[OSÄKER: U-P01-01]` (`p001_pdf001_S`):** Dagsiffran i `In Audit. Gustav. Majori d. 14. Aprilis ANNI MDCCXXXIX.` är handskriven med brunt bläck i tryckets blanklucka. En inzoomad bildbeskärning visar sannolikt `14.`, men andra siffran är kraftigt dragen och kan eventuellt vara ändrad eller avse `17.`. Året (`1739`) och månaden (`Aprilis`) är tydligt tryckta.

**Rekommendation inför Gemma 27B:** Använd `19_Ullen_Helsingius_1739_De_natura_constitutione_metaphysicae_Gemma_underlag_v0.1.md` (med den fullständiga arbetsbasen för alla 52 sidor) som enda källunderlag. Översätt i sammanhängande logiska avsnitt (ca 300–600 källord, utan att bryta mitt i en paragraf eller ett citat), följ verkets termbank strikt för distinktionerna `ens`/`essentia`/`existentia`, `affectiones`/`modi` samt `principium essendi/fiendi/cognoscendi`, och låt `U-P01-01` kvarstå markerad för slutkontroll.
