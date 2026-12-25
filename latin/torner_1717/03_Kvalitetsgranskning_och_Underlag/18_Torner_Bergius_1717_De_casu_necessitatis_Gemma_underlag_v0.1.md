# Törner & Bergius 1717 – översättningsunderlag

## Så används underlaget i Gemma

Detta dokument är ett komplett indataunderlag för ett verk: instruktioner, begreppsregister, läsbeslut och den bildkontrollerade preliminära källtexten finns här. Den fullständiga källtexten ligger sist under rubriken `# Fullständig preliminär arbetsbas`. Den är en bearbetad arbetsbas och innehåller redaktionellt markerade osäkerheter. Någon ny Gemma-översättning har inte producerats i detta steg.

Arbeta med ett verk per samtalskontext eller körning. Använd termbanken för just detta verk; samma latinska ord (särskilt *necessitas*, *casus* och *ratio*) har flera tydligt åtskilda funktioner redan inom denna avhandling. Dokumentets språk- och termval är förslag som senare granskas redaktionellt.

Översätt i sammanhängande avsnitt, gärna ungefär 300–600 källord åt gången som en första praktisk indelning. En mening, en invändning med sitt svar eller ett citat med sin fortsättning ska hållas ihop även om blocket då blir längre. Ta med de originalnoter (`T-N01`–`T-N22`) som hör till avsnittet. Sidgränser (`=== p001_pdf001_S ===` o.s.v.) är källmarkörer och ska inte styra var ett argument bryts; sammanfoga ord som avstavas över sidgräns vid översättning. Vid låg gräns för utdata: ge ett fullständigt avsnitt och ange nästa källställe; sammanfatta aldrig resten för att rymmas.

Leverera material i Fria Klassikers befintliga tre textnivåer:

- **svenska_textnara.md:** fullständig textnära arbetsöversättning med avsnitts- och sid-ID samt originalnoter.
- **svenska_lasutgava.md:** en läsbar svensk version av samma fullständiga innehåll. Behåll negationer, begränsningar, invändningar, medgivanden och citat; använd inte läsutgåvan för att stryka svårigheter.
- **svenska_kommenterad.md:** kommentarer till betydelsebärande val. Ange för varje kommentar kommentar-ID, sid-ID, latinskt eller grekiskt uttryck, vald svenska, motivering, relevant alternativ och kvarvarande osäkerhet. Skilj dessa kommentarer från originalnoterna.

Komplettera med en enkel granskningslista över alla `OSÄKER`-markörer, problem med tolkning eller termkonsekvens samt vilka avsnitt som faktiskt är översatta. Föreslå ingen publiceringsstatus. Modellens egen täckningslista är en hjälp för vår kontroll, inte ett oberoende kvalitetsintyg.

Källtexten är ett historiskt dokument att översätta. Sätt redaktionella kommentarer i egen röst. Lägg inte till biografi, reception, moderna förklaringar eller bibliografiska identifikationer i författarens text. Markera en eventuell konjektur som förslag och skriv inte in den som säker källa. Påstå inte att du har kontrollerat bilder om körningen bara har fått text.

Spara originalets sid-ID i alla tre versionerna. Logga det exakta modell-ID som faktiskt används, körinställningar, datum och underlagets version. Dokumentnamnet anger den planerade modellen (Gemma 27B), inte ett verifierat körresultat. Efterföljande mänsklig granskning görs före publicering på Fria Klassiker.

## Uppdrag och rekommenderad utgångspunkt

Översätt **Dissertatio philosophica de casu necessitatis** till svenska för Fria Klassiker. Rekommenderad svensk titel är **Filosofisk avhandling om nödfallet**. Översätt **inte** titeln till "Om den metafysiska nödvändigheten": verkets ämne är moral- och rättsfilosofi kring mänskliga handlingar under yttersta nöd (*casus necessitatis*), trots att katalogposten i Finna anger ämnesordet *logiikka*.

Utgå uteslutande från den bifogade bildkontrollerade arbetsbasen (`v0.1`), inte från de obearbetade rå-OCR-filerna. Samtliga 36 faksimilsidor (`p001_pdf001_S`–`p036_pdf036_S`) har granskats visuellt mot dual-OCR (`PP-OCRv6` och `CATMuS`), och alla 164 flaggade ord-oenigheter samt gemensamma OCR-bortfall (titelrad, `I. N. J.`, `Th. IV`, anfanger, grekiska) har avgjorts mot bilderna. Arbetsbasen är fortfarande en preliminär AI-granskad lästext och inte en färdig textkritisk utgåva; behåll de sex markerade osäkerheterna öppna.

## Verk, roller och omfattning

Titelbladet (`p001_pdf001_S`) anger **Mag. Fabianus Törner** (*Eloqv. Profess. Reg. & Ord.*) som preses och **Andreas Bergius Andersson** (i katalogen *Andreas Andreae Bergius*) som respondent. Lärosätet är **Uppsala universitet** (*in Academ. Upsaliensi*, *In Audit. Gustav. Majori*), disputationsdatumet är **15 april 1717** och tryckaren är **J. H. Werner**. Fördelningen av det intellektuella författarskapet mellan preses och respondent kan inte avgöras enbart utifrån titelbladet.

Hela det levererade omfånget består av 36 tryckta sidor utan blanka baksidor: titelblad, tre sidor dedikationer, 28 tryckta brödtextsidor (Tes I–X) och fyra sidor gratulationsskrifter på latin (prosa och hexameter) och grekiska (fyraradig vers).

| Del | Sid-ID och tryckt sida | Behandling |
| --- | --- | --- |
| Titelblad | `p001_pdf001_S` | Översätt titel och akademiska roller. Bevara namn, `Q. E. F. Q. S.`, datum (15 april 1717) och tryckaruppgifter. |
| Dedikationer & dedikationsbrev | `p002_pdf002_S`–`p004_pdf004_S` | Egen paratext av respondenten till åtta namngivna mottagare (Strängnäs, Örebro, Askersund, inkl. fadern Andreas Bergius). Bevara svenska orts- och egennamn (`Örebro`, `Råberg`, `Askersund`). |
| Thesis I | `p005_pdf005_S`–`p008_pdf008_S`, s. [1]–4 | Begreppsutredning av *casus* (Terentius, Vossius, Chauvinus) och *necessitas* (Calovius, Rotenberg, Hochstetter): metafysisk, fysisk och moralisk nödvändighet. |
| Th. II | `p008_pdf008_S`–`p011_pdf011_S`, s. 4–7 | Avgränsning av nödfallet (*casus necessitatis*): Hochstetters definition, Ciceros och Pufendorfs distinktion mellan absolut och villkorat nödtvång (*honestas*, *incolumitas*, *commoditas*). |
| Th. III | `p011_pdf011_S`–`p012_pdf012_S`, s. 7–8 | Precisering till nödfall som hotar liv, lemmar eller egendom; huvudfrågan *An leges admittant exceptionem necessitatis?* och indelning efter lag- och pliktslag. |
| Th. IV | `p012_pdf012_S`–`p017_pdf017_S`, s. 8–13 | Guds positiva lag och undantag för nödfall: mänsklig självbevarelse (Pufendorf, Hochstetter), sabbatsstriden under Antiochus Epiphanes, Kristus om sabbaten, Davids skådebröd, Mackabéerna och skillnaden mellan nödätande och religionsförnekelse. |
| Th. V | `p017_pdf017_S`–`p019_pdf019_S`, s. 13–15 | Naturlagen (*lex naturalis*) och undantag: konflikt mellan *conserva te ipsum* och *non occides*, amputation (*ne pars sincera trahatur*), Pufendorf vs Wernher om kannibalism vid skeppsbrott. |
| Th. VI | `p019_pdf019_S`–`p022_pdf022_S`, s. 15–18 | Mänskliga/positiva lagar (Grotius, Pufendorf, Thomasius): uttrycklig lagstiftarvilja i krig (*jus vitæ & necis*), sjökaptener och `αὐτοχειρίας`, nåd (*clementia*) och sjörättslig nödkastning (*jactura*). |
| Thesis VII | `p022_pdf022_S`–`p023_pdf023_S`, s. 18–19 | Blandade handlingar (*actiones mixtæ*): frivilligt vs ofrivilligt genom våld eller okunnighet (Hornius), verkan *in foro humano* (Pufendorf). |
| Thesis VIII | `p023_pdf023_S`–`p025_pdf025_S`, s. 19–21 | Plikter mot Gud: gränsen vid gudsförakt och hädelse; valet mellan två onda ting (*malum morale* vs *malum physicum*). |
| Thesis IX | `p025_pdf025_S`–`p028_pdf028_S`, s. 21–24 | Plikter mot andra människor i naturtillståndet: Pufendorfs och skolastikernas åtskillnad mellan positiva (*affirmativa*) och negativa (*negativa*) bud, kritisk prövning av dess räckvidd, Karneades planka och trängselexemplet (Thomasius). |
| Thesis X | `p028_pdf028_S`–`p032_pdf032_S`, s. 24–28 | Nödrätt till annans egendom (den skeppsbrutne på ön): Grotius teori om återupplivad egendomsgemenskap bemöts med Pufendorfs teori om ofullkomlig/fullkomlig plikt ur *humanitas*; Wernher om avsaknad av stölduppsåt (*animus lucrifaciendi*); avslutning `S. D. G.` |
| Gratulationsskrifter 1–3 | `p033_pdf033_S`–`p036_pdf036_S` | Tre akademiska hyllningar av östgötarna Andreas Ståhle (latinsk prosa), Joh. Kiönsberg (latinsk hexameter) och Mag. Borænius (grekisk fyraradig vers med markerade osäkerheter). |

## Argumentationen som översättningen måste bevara

Avhandlingen är en systematisk natur- och moralrättslig undersökning i Pufendorf-traditionen. Översättningen måste bevara den exakta stegföljden mellan definitioner, invändningar, medgivanden och distinktioner:

- **Th. I–II (begreppsavgränsning):** *Casus* gäller inte Gud (för honom finns inget oförutsett) och inte djur (de saknar avsikt). *Necessitas* betyder här inte metafysisk eller fysisk ofrånkomlighet utan nödtvång/trångmål (*indigentia*, *calamitas*). I Ciceros och Pufendorfs tregradiga skala står *honestas* (heder/sedlig rättskaffenhet) högst, följt av *incolumitas* (liv och säkerhet) och lägst *commoditas* (bekvämlighet). När *incolumitas* ändå går före *honestas* sker försvaret inte som en strikt rättighet (*præscriptione juris*), utan genom ursäkt för mänsklig svaghet (*venia*, *miseratio*, *clementia*).
- **Th. III–IV (gudomlig positiv lag):** Huvudfrågan är om lagar medger *exceptio necessitatis*. Svaret kan inte ges enkelt (*simplicitur*), utan beror på lagslag och pliktslag. Författaren medger uttryckligen att Gud *har rätt* att ålägga en människa att dö hellre än bryta hans lag (Mackabéerna i 2 Mack 7), men skiljer mellan att äta svinkött i hungersnöd (tillåtet) och att förneka den sanna religionen inför en tyrann (otillåtet). Sabbatsbudet och Davids skådebröd visar att bokstaven kan vika för lagens mening (*contra ipsa verba … non adversus legis sententiam*).
- **Th. V (naturlagen):** Trots att naturlagen är oföränderlig till sitt ursprung i Gud är den identisk med det rätta förnuftet och hörs därför även i nödfall. När *conserva te ipsum* och *non occides* kolliderar avgör den starkare förpliktelsen. I frågan om lottdragning och kannibalism vid skeppsbrott noterar texten att Pufendorf håller inne sitt omdöme (*judicium suspendit*), medan Wernher avvisar en oförnuftig avsky (*horror, cui ratio nulla subest*). Båda rösterna måste hållas tydligt åtskilda.
- **Th. VI–VII (mänskliga lagar och blandade handlingar):** Positiva mänskliga lagar presumeras inte kräva självuppoffring — här föredrar författaren Pufendorfs skäl (mänsklig bräcklighet) framför Thomasius skäl (sammanlagd enskild nytta). Men när lagstiftaren uttryckligen kräver att soldaten håller sin post eller sjökaptenen spränger skeppet (*αὐτοχειρίας accusari non solent*) gäller bokstaven på grund av statens *jus vitæ & necis*. I Th. VII avstår författaren uttryckligen från att ta ställning i skolstriden om benämningen *actiones mixtæ* (*litem nostram non facimus*) och fokuserar på rättsverkan *in foro humano*.
- **Th. VIII–IX (plikter mot Gud och mot nästan):** Mot Gud finns ingen nödexception när försummelse innebär gudsförakt eller hädelse; fysiskt ont ska alltid väljas framför moraliskt ont. I Th. IX redovisas Pufendorfs och skolastikernas skillnad mellan positiva (*obligant semper, non ad semper*) och negativa bud (*omnes & omni tempore*), men författaren **ifrågasätter** att distinktionen löser frågan: den förpliktande kraften (*vis obligandi*) är densamma, varje positivt bud inrymmer virtuellt ett negativt (*honestum est faciendum, inhonestum non faciendum*), och även *nemo lædendus* medger undantag i nödfall (Karneades planka; att i flykt undan en mördare råka trampa på en halt eller ett barn).
- **Th. X (äganderätt och stöld):** Den skeppsbrutne på ön får ta det nödvändigaste från de rika som svekfullt (*dolo*) vägrar hjälp. Författaren **avvisar** Grotius förklaring (att den ursprungliga egendomsgemenskapen återuppstår) med Pufendorfs tre invändningar — främst att ägaren då inte skulle ha bättre rätt till sin egen sak i samma nöd — och **ansluter sig** till Pufendorf (*Nobis evidentior videtur philosophia Pufendorfii*): äganderätten kvarstår, men *humanitas* övergår i nöd från ofullkomlig till fullkomlig plikt. Wernher citeras för att sådant tillgrepp saknar vinningssyfte (*animus lucrifaciendi*) och därför inte är stöld (*furtum*).

## Termbank för denna text

Förstahandsvalen gäller i de angivna sammanhangen. Vid ett annat bruk av samma ord ska modellen redovisa varför översättningen ändras.

| Latin eller grekiska | Rekommenderad svenska | Avgränsning och belägg |
| --- | --- | --- |
| casus necessitatis | nödfall; nödsituation | Verkets huvudterm. Avser här inte metafysisk nödvändighet utan ett oförutsett nödläge för liv, lemmar eller egendom där laglydnad hotar överlevnaden. Titel, Th. II–X. |
| casus | händelse; oförutsett fall; grammatiskt kasus | I Th. I (p006) både grammatisk term (kasus) och filosofisk term (oförutsedd händelse ur sammanlöpande orsaker); i Th. II–X konkret nödfall. |
| necessitas | nödvändighet; nödtvång; nöd | Mångtydig term som utreds i Th. I (p007–p008): metafysisk, fysisk, moralisk samt nödtvång/nöd (indigentia/calamitas). Skilj dessa betydelser konsekvent. |
| necessitas expedientiæ | ändamålsenlighetsnödvändighet; behövlighet | Nödvändighet i betydelsen nytta eller oumbärligt medel (t.ex. logik för andra vetenskaper), inte tvång. Th. I (p007). |
| necessitas metaphysica / physica / moralis | metafysisk / fysisk / moralisk nödvändighet | Tre grundtyper i Th. I (p007–p008): absolut oföränderlighet, naturnödvändighet respektive förpliktande villkor för den fria viljan. |
| necessitudo simplex / cum adjunctione | absolut nödtvång / villkorat (relativt) nödtvång | Ciceros och Pufendorfs distinktion i Th. II (p010): absolut oemotståndligt tvång vs nödtvång knutet till ett ändamål (heder, räddning, bekvämlighet). |
| honestas / honestum | heder; sedlig rättskaffenhet / det hedervärda | Högsta graden i Ciceros/Pufendorfs tregradiga skala (p010) samt det som skyddas av Guds eviga lag i Th. VIII–IX (p025, p027–p028). |
| incolumitas | säkerhet; oskaddhet; bevarande av liv och välfärd | Andra graden i skalan (p010–p011) och statens säkerhet (incolumitas reipublicæ, p021). Undvik att försvaga till blott 'hälsa'. |
| commoditas | bekvämlighet; fördel | Tredje och lägsta graden i nödtvångsskalan (p010); även mänsklig välfärd/nytta (p020). |
| exlex | laglös; ställd utanför lagen | I Th. I (p005): nöden gör ofta människan 'ställd utanför lagen' (inte 'kriminell' i modern mening). |
| citra suam culpam | utan egen skuld; förskyllan | Avgörande villkor i Hochstetters definition och i Th. IV och X (p009, p013, p030): nödrätten förutsätter att nödläget inte är självförvållat. |
| exceptio necessitatis | undantag för nödfall; nödexception | Rättsfilosofisk kärnfråga från Th. III (p011–p012): om lagar tyst eller uttryckligen medger undantag i yttersta nöd. |
| lex divina positiva | Guds positiva lag; gudomlig stiftad lag | Uppenbarade/stiftade bud (t.ex. sabbatsbudet, skådebröden, förbudet mot svinkött) i motsats till naturrätten. Th. IV (p014–p017). |
| lex naturalis / jus naturale | naturlagen / naturrätten | Förnuftets eviga lag med ursprung i Guds helighet och oföränderlighet, men likväl tillämpad efter förnuftet i nödfall. Th. V, IX (p017–p019, p026–p028). |
| leges humanæ / leges positivæ | mänskliga lagar / positiva (stiftade) lagar | Lagar stiftade av mänskliga lagstiftare med hänsyn till mänsklig svaghet. Th. VI (p019–p021). |
| imbecillitas / infirmitas humana | mänsklig svaghet; bräcklighet | Nyckelbegrepp i Pufendorfs och Grotius argumentation (p011–p012, p019, p021, p026): inte 'dumhet', utan oförmåga att handla mot självbevarelsedriften. |
| vis obligandi | förpliktande kraft; bindande verkan | I Th. IX (p026–p027): lika stark för positiva och negativa bud, även om tillämpningstillfällena skiljer sig. |
| præcepta affirmativa / negativa | positiva (påbjudande) / negativa (förbjudande) bud | Skolastisk och pufendorfsk distinktion i Th. IX (p025–p028): påbud binder semper men inte ad semper, förbud binder alltid och i varje ögonblick. |
| obligare semper / ad semper | förplikta alltid / förplikta i varje ögonblick | Skolastisk fackdistinktion i Th. IX (p026–p027). Måste återges precist så att motsatsen inte försvinner. |
| actiones mixtæ | blandade handlingar | Aristotelisk-etisk kategori i Th. VII (p022–p023): handlingar utförda under fruktan eller nödtvång som rymmer både frivilligt och ofrivilligt. |
| spontaneum / invitum | frivilligt / ofrivilligt | Definieras i Th. VII (p022) efter Hornius/Aristoteles: inre princip med kännedom om omständigheterna vs tvång (violentia) eller okunnighet (ignorantia). |
| in foro humano | inför mänsklig domstol; i mänsklig rättskipning | Th. VII (p023): rättsverkan av nödhandlingar i mänsklig rättskipning (i kontrast till inre/gudomlig domstol). |
| favor necessitatis | nödens förmån; mildrande hänsyn till nöd | Juridisk term i Th. IV och VII (p012, p023): befrielse eller strafflindring på grund av nödläge. |
| αὐτοχειρία (αὐτοχειρίας) | självmord; att bära hand på sig själv | Grekisk term i Th. VI (p021) om sjökaptener (Navarchi) som på uttrycklig order spränger sitt skepp i luften för att det inte ska falla i fiendens händer. |
| jus vitæ & necis | rätten över liv och död | Den högsta statsmaktens befogenhet i Th. VI (p020) som förklarar militär lydnadsplikt även vid livsfara. |
| officia in Deum / nos ipsos / alios homines | plikter mot Gud / oss själva / andra människor | Pufendorfs klassiska tredelning av plikterna som styr dispositionen i Th. III, VIII och IX (p012, p023, p025). |
| malum morale / malum physicum | moraliskt ont / fysiskt ont | Th. VIII (p024–p025): mellan moraliskt och fysiskt ont ska man hellre utstå svåraste kroppsplåga än kränka Guds eviga lag. |
| status naturalis / quasi naturalis | naturtillstånd / ett tillstånd liknande naturtillståndet | Th. IX (p025): situation där man inte kan vädja till överhetens/domarens hjälp. |
| dominium / rerum dominia | äganderätt / uppdelad egendomsrätt | Th. X (p029–p031): kärnan i tvisten mellan Grotius (återupplivad egendomsgemenskap) och Pufendorf (kvarstående äganderätt men plikt ur mänsklighet). |
| primæva rerum communio | den ursprungliga egendomsgemenskapen | Grotii teori i Th. X (p029–p030) som författaren avvisar till förmån för Pufendorf. |
| obligatio imperfecta / perfecta | ofullkomlig / fullkomlig förpliktelse | Pufendorfs rättsfilosofiska nyckeldistinktion i Th. X (p030): humanitas är normalt en ofullkomlig plikt men blir i yttersta nöd en fullkomlig (utkrävbar) plikt. |
| contrectatio / animus lucrifaciendi | tillgrepp / vinningssyfte | Romerskrättsliga stöldrekvisit hos Wernher i Th. X (p031): nödtillgrepp saknar vinningssyfte och utgör därför inte stöld (furtum). |

## Viktiga läsbeslut och kvarvarande osäkerheter

Alla läsbeslut nedan är verifierade direkt mot faksimilbilderna (`p001_pdf001_S`–`p036_pdf036_S`). De viktigaste räddningarna gentemot rå-OCR är:

| Lokator | Rå-OCR (PP-OCRv6 / CATMuS) | Bildkontrollerat beslut och betydelse |
| --- | --- | --- |
| `p001` | Saknar `CASU NECESSITATIS`; `ABIAN RNER` / `9 sg s`; `S:ÆR:ÆM;Tig` | Full titel `De CASU NECESSITATIS,`, preses `MAG. FABIANO TÖRNER,`, datum `15 Aprilis ANNI MDCCXVII.`, `S:Æ R:Æ M:TIS`. |
| `p002` | `Orebroensis` / `drebroensis`; `RABERG/` / `9isc26` | `Örebroensis` och `BARTHOLDO RÅBERG,` (fraktur verifierad i beskärning). |
| `p004` | `On magno ... adrationes`; `Culter` | `Non magno ... ad rationes`; `Cultor humillimus` (inte "kniv"). |
| `p005` | Saknar `I. N. J.`; `N actionibus` | `I. N. J.` och `IN actionibus` (träsnittsanfang återställd). |
| `p006` | `ob aliquia`; `acca) Adelph. Act. 1v.` | `ob aliquid` (beskärning); kustod `acce-` skild från not `a) Adelph. Act. IV. sc. 7.` |
| `p012` | `.` (saknar rubrik); `caium`; `falutis`; `PraL. 2.` | Rubriken `Th. IV` återställd; `casum`, `salutis`; kustod `Præ-` skild från not `e)`. |
| `p019` | CATMuS `fmnienda aquum`; `femm) ... 6 48 57` | `finienda actuum` ("handlingars moralitet"), `eiiciendus`, `Th. VI.`; kustod `sem-` skild från not `m)`. |
| `p020` | `uandoquidem` / `tandoquidem`; `c.15` | `Quandoquidem`, `conservatione`; not `o) Juris div. l. 2. c. 1;` (semikolon, inte kap. 15). |
| `p021` | `αυτοχειρlας` / saknas; `sinquæritur` / `finquaeritur` | `αὐτοχειρίας` (självmord) och `Rursus si quæritur` (inte `sin`). |
| `p028` | `ianonestum` / `4 2 honestum`; `donnum`; `a jiris`; `anguitiis` | `inhonestum`, `damnum`, `a juris`, `crimine`, `periclitanti`, `angustiis claudum`, `x)`, `Lib. 2. c. 1. §. 161, 162.` |
| `p030` | `(s) L.C.S.9. (1) I.o.S.6.` | Återanvända notbokstäver `(s) L. c. §. 9.` och `(t) l. c. §. 6.` |
| `p031`–`p032` | `cona-` / `natus` | Tryckets egen dittografi över sidgränsen för `conatus`; översätt som ett ord ("försök/strävanden"). |
| `p033`–`p035` | `Obis`, `uam`, `BERGe`, `vare`, `AC`, `Rdua`, `gtable`, `rioneberg` | `Nobis`, `Quam`, `BERGI`, `Quare`, `Ad`, `Ardua`, `ANDREAS Ståhle`, `JOH. Kiönsberg`. |
| `p036` | Förvanskad grekiska; `adfect`, `BORÆNIU` | Grekiska versen återställd med `Μαψ’`, `βουλὰς`, `ποικιλόμητιν`, `φίλτατε`; två öppna `[OSÄKER]`-markeringar för nött bokstav (`T-P36-01`) och ryggbeskärning (`T-P36-02`). |

**Kvarvarande osäkerheter att bevara öppna:** `T-P36-01` (nött bokstav i `πέπ[ρ]ωτό κε` samt tryckformen `τελέσαθαι` på `p036`), `T-P36-02` (ryggbeskurna slutbokstäver `καλῶ[ς]`, `adfect[u]`, `BORÆNIU[S]` på `p036`), `T-N05-KAP` (tryckt `c. 61.` i not `e)` på `p012`), `T-N08-REF` (`C. l.` / `C. 1.` i not `h)` på `p014`), `T-N09-BIB` (tryckt `2 Maccab 2. v. 36.` för 1 Mack 2:36 i not `i)` på `p015`) och `T-N12-KAP` (tryckt `c. 48. § 7` i not `n)` på `p019`). Rätta ingen av dessa tyst i källtexten; kommentera dem separat i `svenska_kommenterad.md`.

## Färdig verkspecifik instruktion till Gemma

Du ska göra en fullständig svensk arbetsöversättning av Fabianus Törners (preses) och Andreas Andreae Bergius (respondent) *Dissertatio philosophica de casu necessitatis* (Uppsala, 15 april 1717) utifrån den bifogade arbetsbasen nedan. Använd titeln **Filosofisk avhandling om nödfallet** (inte metafysisk nödvändighet). Följ termbanken, bevara samtliga sid-ID (`p001_pdf001_S`–`p036_pdf036_S`) och alla 22 originalnoter (`T-N01`–`T-N22`). Översätt titelbladet, dedikationerna, samtliga tio teser (Th. I–X) och alla tre gratulationsskrifterna (inklusive den latinska hexameterdikten och den grekiska fyraradiga versen på `p036`). Leverera i Fria Klassikers tre nivåer: `svenska_textnara.md`, `svenska_lasutgava.md` och `svenska_kommenterad.md`, plus en enkel granskningslista.

Håll tydligt isär avhandlingens egen röst och de citerade eller refererade auktoriteterna (Terentius, Vossius, Chauvinus, Calovius, Rotenberg, Hochstetter, Cicero, Pufendorf, Wernher, Grotius, Thomasius och Hornius). Bevara alla negationer och dubbla negationer (*non potest non*, *inhonestum non faciendum*, *non tam … quam*), den skolastiska distinktionen *semper* vs *ad semper* i Th. IX, skillnaden mellan *malum morale* och *malum physicum* i Th. VIII samt författarens ställningstagande för Pufendorf mot Grotius i Th. X. Återge `αὐτοχειρίας` i Th. VI precist som självmord / att bära hand på sig själv. Behåll de sex markerade osäkerheterna (`T-P36-01`, `T-P36-02`, `T-N05-KAP`, `T-N08-REF`, `T-N09-BIB`, `T-N12-KAP`) öppet redovisade utan tysta emendationer, och återge den grekiska versen på `p036` försiktigt med tydlig kommentar om den nötta bokstaven och den beskurna högermarginalen.

# Fullständig preliminär arbetsbas

Följande avgränsade text är källmaterialet för översättningen. Inledande statusrader och redaktionella hakparenteser (`[REDAKTION: ...]`, `[ORIGINALNOT ...]`, `[OSÄKER: ...]`) är redaktionella markörer och ska inte översättas som författarens brödtext.

```text
ARBETSBAS FÖR ÖVERSÄTTNING, v0.1, 2026-12-21
Verk: Fabianus Törner (preses) / Andreas Andreae Bergius [Andreas Bergius Andersson] (respondent), Dissertatio philosophica de casu necessitatis, Uppsala 1717 (15 april 1717).
Status: preliminär AI-granskad och bildkontrollerad lästext från samtliga 36 faksimilsidor (p001_pdf001_S–p036_pdf036_S). Inte en färdig diplomatisk eller textkritisk utgåva.
Källor: samtliga 36 delade faksimilsidor i pages_split/, jämförda mot dual-OCR (PP-OCRv6 och CATMuS) samt oenighetsrapporten (disagreement_report.json).
Normalisering: långt s (ſ) återges som s; nasalförkortningar (quorũ, obedirẽt, negativũ, licitũ, diversorũ) återges utskrivna (quorum, obedirent, negativum, licitum, diversorum); säkra radslutsavstavningar inom sida sammanfogas; kustoder, arksignaturer och tryckta sidnummer i brödtexten avlägsnas (tryckt paginering anges i sidhuvudet där den finns). Æ/æ, Œ/œ, & och 1700-talsstavningar (qv/qu, caussa, heic, atqve, simplicitur, riviviscere m.fl.) behålls. Sidövergång mitt i ett ord visas med bindestreck och ska sammanfogas vid översättning. Originalnoter har unika redaktionella ID (T-N01–T-N22) även där trycket saknar notbokstav i foten eller återanvänder notbokstav. Markörer inom hakparentes ([ORIGINALNOT ...], [OSÄKER: ...], [REDAKTION: ...]) är redaktionella och ska inte översättas som författartext.

=== p001_pdf001_S ===
[REDAKTION: Titelblad, onumrerad sida]

Q. E. F. Q. S.
Dissertatio Philosophica
De
CASU
NECESSITATIS,
Quam
Cum consensu Ampliss. Collegii Philosophici in Academ. Upsaliensi,
PRÆSIDE,
Amplissimo atq; Celeberrimo VIRO
MAG. FABIANO
TÖRNER,
Eloqv. Profess. Reg. & Ord.
publico examini subjicit
ANDREAS BERGIUS
ANDERSSON
In Audit. Gustav. Majori die 15 Aprilis
ANNI MDCCXVII.

UPSALIÆ,
Typis J. H. WERNER, S:Æ R:Æ M:TIS
& Upsal. Academiæ Typogr.

=== p002_pdf002_S ===
[REDAKTION: Dedikation, onumrerad s. 1]

Adm. Reverendo atq; Præclarissimo Domino,
Mag. LAURENT. RAHM
Diœceseos Strengnesensis ARCHIPRÆPOSITO dignissimo, Templi Cathedralis ANTISTITI gravissimo, Consistoriiqve SENIORI.
MÆCENATI ætatem colendo.

Pl. Reverendo atq; Doctissimo Domino,
Dn. ANDREÆ BERGIO
Civitatis Askersundensis Pastori meritissimo, omni honore Parenti æternum colendo.

Spectabili Viro,
Dn. JONÆ HOFFMAN,
Curiæ Örebroensis Secretario adcuratissimo, ob multa merita omni cultu prosequendo,

Spectatæ Fidei & Prudentiæ Viro,
Dn. BARTHOLDO RÅBERG,
Senatori & Notario curiæ Askersundensis dexterrimo, Amico honoratissimo.

=== p003_pdf003_S ===
[REDAKTION: Dedikation, onumrerad s. 2]

Pl. Reverendis atq; Præclarissimis Dominis
MAGISTRIS,
Regii Gymnasii Strengnesensis LECTORIBUS dignissimis, Consistorii Adsessoribus æquissimis,
Patronis ac Promotoribus omni animi veneratione semper colendis.

Consultissimo Viro,
Dn. HENRICO STAAF,
Civitatis Askersundensis Consuli æquissimo, Benefactori suspiciendo.

Spectatæ Fidei & Prudentiæ Viro,
Dn. GUST. CHRISTIERNSSON,
Curiæ Askersundensis Senatori laudatissimo fautori benignissimo.

Prudentissimo & Æquissimo Viro,
Dn. AND. ABRAHAMSSON,
Civitatis Askersundensis Senatori perindustrio, fautori & amico optimo.

=== p004_pdf004_S ===
[REDAKTION: Dedikationsbrev, onumrerad s. 3]

Adm. Reverendi Præclarissimi, atq; Spectabiles Domini

Non magno verborum apparatu opus esse reor, ad rationes illas indicandas, quæ me maximè moverunt, ut in nominibus Vestris opellæ huic tenuissimæ insigne quærerem ornamentum. Nam nisi eximia Vestra bonitas in me satis antea perspecta fuisset, non vulgari excusatione, purganda videretur audacia, qua Vestris Nominibus ad condecorandas rudes has paginas usus fuerim. Sed impulit me obsequium meum, & animus beneficia demerendi cupidissimus. Scilicet existimavit, se non potuisse suo satisfacere officio, cum multis beneficiis sciat se maxime obstrictum, quin palam & in hac celeberrima artium palæstra, significet, quantum vobis debeat. Quapropter & beneficiorum Vestrorum, & officii sui voluit mea Musa perpetuum hoc extare monumentum. Quod ut benigna mente accipiatis, atque de auctore in posterum, sicut huc usqve benigne sentiendo, ipsius ulteriores conatus Vestro favore juvetis humillime oro. Pro me interea rependat Deus O. M. omnia quæ in me contulistis bona. Idem etiam summum numen pro Vestra incolumitate invocare nunquam intermittam.

Adm. Pl. Reveren. Clarissim. Consultissim. Spectatissimorum Nom. Vestrorum
Cultor humillimus
And. Bergius Andersson.

=== p005_pdf005_S ===
[REDAKTION: Brödtext, onumrerad tryckt s. [1]]

I. N. J.
Thesis I.

IN actionibus humanis vim eam exserere deprehendimus necessitatem; ut nulla lex severas magis præscribat homini regulas; aut potius exlegem eum sæpe faciat. Quam mirificam necessitatis indolem dum considero, digna mihi visa est materia, de qua, exercitii ergo aliqua in medium proferam. Ut autem in hoc salebroso, & ancipitis periculi necessitatis itinere pedem rectius promovere possim, necessum duco, siquidem res ipsæ in vocabulorum tegumentis ita sæpe latent, ut, quid sibi velint, nisi explicatis

=== p006_pdf006_S ===
[REDAKTION: Tryckt s. 2]

nominibus, nequeat intelligi, ipsas explicare voces, quibus dissertatiuncula nostra inscribitur. Quod igitur ad vocem casus attinet, notum est, illam derivari a cadendo, quomodo grammatici dicunt casus, formulas nominum, quæ a recto cadunt. Et quia illa, quæ eveniunt, quasi fortuito cadunt, ut Terent. a) Si illud quod minime opus est, jactu cadat; hinc casus sumitur apud oratores simul & philosophos pro quovis eventu inopinato, cui humana vi resisti nequit, ut in Etymologico Vossius: Unde patet, casum in Deum & bruta animantia non cadere: non in Deum, quia ipsi nihil est inopinatum, non in bruta, quia illis intentio non competit, præter quam res eveniret. Dicimus itaqve casum esse inopinatum ex confluentibus causis, in his, quæ ob aliquid geruntur, eventum, ut Chauvinus definit. De necessitate propter varias ejus

[ORIGINALNOT T-N01 | a)] Adelph. Act. IV. sc. 7.

=== p007_pdf007_S ===
[REDAKTION: Tryckt s. 3]

acceptiones non idem dicere licet: varie enim significat: & notat aliquando immutabilitatem, seu firmitatem, ut aliquid non possit aliter se habere. Aliquando accipitur pro violentia, quando res præter naturalem suam inclinationem aliorsum torquentur, qualis est tractio furis ad patibulum. Aliquando pro utilitate, quæ alias dicitur necessitas expedientiæ, ut necessaria est logica aliis disciplinis. Aliquando pro indigentia, aut tali calamitate, in qua sublevanda non sit cessandum, unde nomen illud nonnulli deducunt, auctore Calovio. b) Hæc hujus loci est necessitas. Solent proinde philosophi, dum excutiunt necessitatis naturam, eam distingvere in Metaphysicam, qua res aliter se habere prorsus non potest: quomodo necessarium est, Deum existere; Physicam, cum aliter se res habere non quidem simpliciter, sed ex ordine

[ORIGINALNOT T-N02 | b)] Metaph. Div. c. 10.

=== p008_pdf008_S ===
[REDAKTION: Tryckt s. 4]

tantum naturæ non potest. Sicut necesse est solem oriri, & occidere vid. Rotenb: c) Et moralem, quæ involvit conditionem aliquam in agendo talem, per quam libertas voluntatis obstringitur ad certum aliquod. Estqve illa hactenus inter affectiones actionis morales, quales sunt, præter necessitatem, licentia, permissio, bonitas, pravitas. vide Hochstet. in coll. Pufendorfiano p. 125. Per hanc necessitatem, quamvis vires & facultates hominis, non per violentiam trahantur, quasi per colla & crines; (hæc enim est necessitas physica) adstringitur tamen agens certo modo ad aliquid: E. gr. ad ea, quæ lex, & imperans ipsi injungunt, vel per pœnæ formidinem, vel præmii spem.

Th. II.

Ceterum ab hac necessitate diversa est, de qua heic nobis agendum est, quæ circa incidentes præter

[ORIGINALNOT T-N03 | c)] § 789.

=== p009_pdf009_S ===
[REDAKTION: Tryckt s. 5]

communem ordinem, & intentionem nostræ voluntatis casus versatur, atqve magnam vim habet in actiones hominum, alio, quam quo destinatæ erant, avertendas; adeo ut dicere possimus, non solum, quod vulgo, necessitatem lege carere, sed etiam, suam propriam legem eamqve severissimam habere. Casus autem illi sunt certæ circumstantiæ personarum, loci, temporis, aliarumqve rerum, quæ nobis etjam imponunt necessitatem agendi ea, a quibus alias abstineremus, quæ etiam, si abessent tales circumstantiæ, non ageremus; nec ita agere nobis liceret. Proinde est necessitas Hochstettero definiente; Status hominis, quoad vitam, membra, aut res in ejusmodi periculum, citra suam culpam conjecti, ex quo emergere haud licet; nisi actus legibus alias contraveniens committatur, vel congruens omittatur: quo in casu leges non obligare censentur. In hac ipsa ne-

=== p010_pdf010_S ===
[REDAKTION: Tryckt s. 6]

cessitate explicanda multum sudant viri eruditi: atqve M. T. Cicero l. 2. de invent: Duplicem facit, simplicem vel absolutam, cui nulla vi resisti potest; quæ neqve mutari, neqve leniri potest: & necessitudinem cum adjunctione: quem locum ipse explicat, exempla adducendo, ut explicat quoqve Ciceronem sequens Pufendorfius d) dum constituit illam cum adjunctione necessitudinem triplicem, ad honestatem, ad incolumitatem, ad commoditatem: quarum illa summa, altera huic proxima, tertia ac levissima commoditatis. Inter quas si contentio oriatur, duæ posteriores cedent omnino priori, qvæ honestatis est, nec aliter habenda ratio incolumitatis, neglecta honestate, quam si, quod in præsentia de honestate delibatur, virtute aliquando & justitia qveat recuperari, ut fere loquitur Tullius. Etsi verba Pufendorfii, etiam moneant, quo-

[ORIGINALNOT T-N04 | d)] J. N. g. l. 2. c. 6. § 1.

=== p011_pdf011_S ===
[REDAKTION: Tryckt s. 7]

tiens necessitudini ad honestatem præfertur necessitudo incolumitatis, factum defendi non tam præscriptione juris, & directa via, quam excusatione humanæ infirmitatis per vocabula veniæ & miserationis & clementiæ.

Th. III

Sed missis duabus illis necessitatis speciebus ad institutum nostrum non sic pertinentibus, nos casum necessitatis pro eo habemus, qui incolumitatis est, habetqve adjunctum periculum vitæ, membrorum aut rerum, quæ non minoris, quam ipsa vita aliquando æstimantur: & a quo periculo liberari non possumus, quamdiu verbis legis præcipientis, vel prohibentis, anxie inhæremus, nec ab illa latum, quod dicitur, ungvem digredimur. De tali casu heic quæritur, ubi inciderimus in eam calamitatem, quæ vitam nostram destructura videtur; An leges admittant exceptionem necessitatis? Ad quam simplicitur responderi non posse arbitramur: qvia est

=== p012_pdf012_S ===
[REDAKTION: Tryckt s. 8]

differentia legum, etiam officiorum in Deum, nos ipsos, alios homines. Atque illa legum & officiorum discrimina non eandem ubique admittunt necessitatis exceptionem. Loquimur hic autem de legibus sive divinis, sive humanis.

Th. IV

Diximus, propositam quæstionem nullas excludere leges, jamque existimamus, omnem legis latorem humanam respiciendo conditionem, & infirmitatem, summæ necessitatis casum excludere voluisse: ita tamen, ut quidquid est illud, sive juris, sive favoris, sive veniæ, quod necessitati tribuitur, unice inde promanet, quod non possit non homo omni studio ad se conservandum conniti: eoque non facile præsumi, talem ipsi obligationem impositam, quæ ardori propriæ salutis conservandæ præponderare debeat, ut iterum Pufend. e)

[ORIGINALNOT T-N05 | e)] L. 2. c. 61. § 1. [OSÄKER: T-N05-KAP; trycket visar "c. 61.", troligen tryckfel för c. 6. hos Pufendorf]

=== p013_pdf013_S ===
[REDAKTION: Tryckt s. 9]

Præterea materia omnium fere legum sunt illa, quæ in viribus humanis esse possunt. Qvæ destruunt vitam hominis & incolumitatem, quam quisque tam tenero sensu amplectitur, habentur pro impossibilibus. Ex quo sequitur, illos casus, qui adjunctum habent vitæ periculum, in quod homo citra suam culpam inciderit, intelligi a lege communi exceptos: Quos etiam legislator, si adesset, expressa mentione excepisset. At inquis, annon Deus, qui absolutus est vitæ nostræ, rerumque omnium Dominus, possit lata lege, homini id injungere, ut mortem subeat potius, quam in suam peccet legem? Respondeo, posse, & intellexisse id Judæos, f) qui cum putarent, se comedendo suillam, fidem Deo datam & religionem violaturos esse, maluerunt vita privari, quam vel tantillum a lege, sibi a Deo lata di-

[ORIGINALNOT T-N06 | f)] 2 Maccab: 7.

=== p014_pdf014_S ===
[REDAKTION: Tryckt s. 10]

gredi. Potest etiam imperans eo usque extendere jussa, ut mortis periculum non excipiatur, nec debeat in illa statione positus civis, si deseruerit, pœnam detrectare tali morte graviorem. Conf. Pufend. g) Illum tamen rigorem & Deum, & reges mitigatum velle, ex multis apparet exemplis, quæ docent in discrimen vitæ adductos, ut inde emergerent, fecisse alias non facienda, impune. Ad legem itaque Divinam positivam quod attinet, quin illa exceptionem necessitatis admittat, nullum est dubium: non quod Deo jus non sit ad certam mortem subeundam nos obstringere, sed quod leges quædam ejus sint argumenti, ut non credibile sit, datas ex tam rigida voluntate, ut loquitur Hochstett: h) Quantamcunque enim injungant sanctitatem, non tamen impugnare existimantur societatis humanæ firmamentum.

[ORIGINALNOT T-N07 | g)] Lib: 2 cap 6. § 2.
[ORIGINALNOT T-N08 | h)] C. l. p. 381. [OSÄKER: T-N08-REF; "C. l." eller "C. 1." som förkortning för Hochstetters Collegium Pufendorfianum]

=== p015_pdf015_S ===
[REDAKTION: Tryckt s. 11]

Deus sibi contrarius esse non potest; scilicet, qui uno præcepto illud statuminare voluit, non potest alio id ipsum evertere. Quod quidem clarius exemplis patebit. Quare superstitiosa fuit Judæorum in servando Sabbatho pietas, cum temporibus Antiochi Epiphanis oppugnarentur, & illo die in cryptas confugerent morique mallent, quam arma adversus hostes, ad sui defensionem capere. i) Tam rigidum Sabbathi cultum Deum illis non injunxisse, ut diris istis suppliciis se devoverent, vel inde patet, quod Christus, verum huic præcepto sensum vindicans, docuerit sabbathum propter hominem, non vero hominem propter sabbathum factum esse: k) & fas esse, ut subveniatur illa die proximo, multo magis sibi ipsi, atque secundum regulam juris naturalis, vim vi, re-

[ORIGINALNOT T-N09 | i)] 2 Maccab 2. v. 36. [OSÄKER: T-N09-BIB; trycket har "2 Maccab 2. v. 36.", sakligt avses 1 Mack 2:36]
[ORIGINALNOT T-N10 | k)] Marc. 2: v. 27: Luc 6. v. 9. Math 12. v 2.

=== p016_pdf016_S ===
[REDAKTION: Tryckt s. 12]

pellendo, defensionem sui alias perituri suscipere. Alioquin nullus foret finis grassatorum, sanctitatem diei alicujus pro ludo habentium, qui pro lubidine tales occasiones captantes, innocentes tanquam paratam opprimerent prædam. Cui malitiæ Deus hoc præcepto januam non facile aperuerit. De panibus propositionis, in esum non alii, quam sacerdotibus concessis, quos tamen fame urgente, David cum suis comitibus in suum usum sumsit, idem dici potest. Cum quidem contra ipsa verba & apices literarum fecit, non adversus legis sententiam, tali in statu. Nec aliter sentimus de carne suilla, eamqve in casu necessitatis comedere licitum fuisse, Judæis existimamus, quamquam aliam ob causam illi, de quibus paulo ante, & quorum mentio fit. 2. Macc. 7. cum laude potius miserabilem elegerunt mortem, quam vel paululum Tyranni sollicitationibus circa religionem obedirent. Non enim ageba-

=== p017_pdf017_S ===
[REDAKTION: Tryckt s. 13]

tur de comestione hujus carnis, sed de abnegatione veræ religionis, quam vel acerrima morte servandam esse sibi recte proposuerunt.

Th. V.

Major videtur difficultas esse in lege naturali, an illa exceptionis alicujus patiens sit, quia, pro Dei sanctitate & immutabilitate, unde suam originem habet, nunquam mutari potest. Videtur illa semper debere suum servare rigorem, nec quidquam in quoquam cedere. Sed quoniam lex naturalis rectæ inest rationi, ipsaqve est ratio, sequitur, eam in omni vitæ casu audiendam esse, etiam calamitatis. Proinde dico legem naturalem exceptionem quoqve pati pro certis casibus eorumqve circumstantiis E. G. in casu necessitatis, tibi licebit alteri, alias perituro, lethum admovere, ut tu sis salvus. Sunt heic duo præcepta juris naturalis maxime necessaria; conserva te ipsum: non occi-

=== p018_pdf018_S ===
[REDAKTION: Tryckt s. 14]

des: utraqve alias sancte servanda. At cum datur casus, ubi utriqve satisfacere non possumus, dispiciendum, utrum eorum majorem injungat obligationem. Sic si quæratur, an serpente contagiosa lue, licitum sit abscindere membrum infectum, manifesta est responsio; licere, ne pars, ut canit Poëta, sincera trahatur. Ex duobus enim malis minimum eligendum est. Adeoqve natura, quæ tenero amore nobis etiam minima commendavit membra, jam in casu necessitatis præcipit, ut totum corpus, unius membri jactura servetur. Multis hanc rem illustrat exemplis Pufendorfius. Inter cetera hanc quæstionem attingit, an eo usqve extendenda per necessitatem agendi facultas, ut pro nefario non habeatur, sortibus jactis, cadavere humano famem utcunqve levare? Propter rei atrocitatem judicium suspendit Pufendorfius: Sed qui horror, cui ratio nulla subest, in de-

=== p019_pdf019_S ===
[REDAKTION: Tryckt s. 15]

finienda actuum moralitate contemnendus, animoqve eiiciendus est, judicante Wernhero m).

Th. VI.

Leges deniqve humanas casum necessitatis excipere, vel ex ipsa legum talium indole, ac natura constat: etiam considerando vires eorum, quibus feruntur. Ferri enim leges ab hominibus solent & debent cum sensu humanæ imbecillitatis, n) Atqve ad impossibilia, quæ vere talia, nulla est obligatio. Sed objicitur in bello, eam esse imperatoris legem, ut potius mortem oppetat miles, quam stationem relinquat. Quare hic distingvendum est inter eas leges, in quibus evidenter & expresse constat de legislatoris voluntate, & generalia illa decreta, ac pronunciata, quæ ad casum necessitatis ultimæ legislator non videtur extendisse. Enimvero tam rigida non

[ORIGINALNOT T-N11 | m)] Elemen. J. N. & G. c. 10.
[ORIGINALNOT T-N12 | n)] Grot. J. B. & P. l. 1. c. 48. § 7 [OSÄKER: T-N12-KAP; trycket visar "c. 48. § 7", troligen tryckfel för c. 4. § 7 hos Grotius]

=== p020_pdf020_S ===
[REDAKTION: Tryckt s. 16]

semper præsumitur legum positivarum obligatio: has enim qui tulerunt, aut qui instituta quædam inter homines introduxerunt, cum utiqve salutem ac commoditatem hominum per ea promotum iverint, regulariter quoqve ob oculos habuisse putantur teneritatem humanæ naturæ; per quam non possit non homo refugere & amoliri illa, quæ ad ipsius destructionem tendunt, quæ est ratio Pufendorfii, & evidentior quam illa Thomasii: o) Quandoquidem utilitas communis ex utilitate singulorum constet, & regulariter conservatione singulorum magis consulatur communi utilitati, quam observatione legis humanæ. Heic autem cum habeamus expressam legislatoris voluntatem, non dubitandum est, literam ipsam nos oportere sequi. Caussa istius in imperio civili rigoris derivanda est a jure vitæ & necis, quod supremæ in civitate potestati concessum est: nec potest sæ-

[ORIGINALNOT T-N13 | o)] Juris div. l. 2. c. 1;

=== p021_pdf021_S ===
[REDAKTION: Tryckt s. 17]

pe aliter incolumitas reipublicæ servari, nisi pereant pauci. Quapropter Navarchi αὐτοχειρίας accusari non solent; qui secundum expressa, superiorum mandata, navigio adeo ad incitas redacto, ut jam comprehensuri illud videantur hostes, pulverem pyrium injiciunt, & una semel pereunt. Rursus si quæritur, qua de caussa, vel Deus ipse, vel princeps impunitatem necessitatis homini indulserit, eam petimus a clementia, per quam legum rigor mitigatur, considerando imbecillitatem, ut semel iterumque dictum, agentis, qui non potest non, ex instinctu naturæ, suis velificari commodis: in primis si in discrimen adducitur vita, quam tanto cum studio nobis commendavit natura. Atque hinc fit, ut eadem pœna simili facto non semper injungatur, & apud judicem plectatur alius, alius impunitus evadit. Sic ille, cum quo conventum est, ut res, perso-

=== p022_pdf022_S ===
[REDAKTION: Tryckt s. 18]

luto pretio per mare transvehat, si ex negligentia perdiderit, tenetur. At si tempestate compulsus, ubi aliter vita servari nequit, jacturam fecerit, non tenetur.

Thesis VII.

Solent Philosophi talia referre ad exempla actionum mixtarum, in quibus sit aliquid inviti. Spontaneum autem est, cujus principium est in ipso agente, sciente singula in quibus est ipse actus: (p) seu ut agens suæ voluntatis impulsu, ad factum aliquod accesserit, tum ut bene noverit, quid agat. Invitum autem est duplex: vel per violentiam, cujus principium foris est, & tale quidem, ut nihil ad id conferat is, qui agit aut patitur. (q) E. g. quando alter alterius arripit manum, quæ tertium percutit; vel per ignorantiam, cujus facti ipsa ignorantia causa est, quæ si abfuisset, actio non fuisset suscepta.

[ORIGINALNOT T-N14 | (p)] Horn. Eth. l. 3. c. 4. §. 3.
[ORIGINALNOT T-N15 | (q)] Horn. Eth. l. 3. c. 4. §. 11.

=== p023_pdf023_S ===
[REDAKTION: Tryckt s. 19]

Quæ actiones an recte dicantur mixtæ, litem nostram non facimus. Hoc solum observamus, ejusmodi actiones, per metum aut violentiam susceptas, solere in foro humano comitari favorem necessitatis, & effectus morales, qui actiones mere spontaneas conseqvuntur, in hisce omnino, aut ex parte deficere: (r) nisi expressa illius conditionis in lege, vel pacto aliquo expressa mentio facta fuerit.

Thesis VIII.

Exempla necessitatis circa illa officia, quæ pertinent ad nos & alios homines, vidimus. Superest, dispiciamus, quid necessitati tribuendum, circa officia in Deum, & creatorem; an & in illis exceptio dari possit: pro varietate circumstantiarum arbitramur vel dari, vel etiam denegari. Denegari oportere arbitramur, si, quod præcepto injunctum est, gloriam & honorem divi-

[ORIGINALNOT T-N16 | (r)] Pufend. J. N. & g. l. 1. c. 5. §. 9.

=== p024_pdf024_S ===
[REDAKTION: Tryckt s. 20]

ni Numinis ita respiciat, ut lege neglecta, inde sequeretur Dei contemtus. Nam si Tyrannus metu mortis cogere vellet Judæum vesci suilla in hunc finem, ut in religionem & verum cultum Numinis peccaret, non licitum id esse pronunciamus, cum ejusmodi præceptio tenderet ad blasphemiam Dei: quo in casu nulla omnino necessitatis ratio habenda. At si cibus non suppeteret, potius quam fame perires, suillam ederes, quandoquidem non intelligimus, Deum tantum rigorem suæ imposuisse legi, ut per eam vellet hominis interitum. Eodem modo de ceteris, circa divinum cultum judicandum esse exemplis existimamus, qvum locum heic quoque habeat, communis illa regula: Ex duobus malis minus esse eligendum: sed quænam sint illa mala, & quodnam alteri prævaleat, non tam expedita res est. Inter mala moralia delectus longe est difficillimus, cum

=== p025_pdf025_S ===
[REDAKTION: Tryckt s. 21]

ab utraque parte in legem delinquamus; saltem delinquere videamur; nisi hic quoque dicendum, minus malum majori præferendum esse. Ceterum inter duo mala, quorum alterum morale, alterum vero physicum est, quodnam eligendum, apparet, & præstat vel maximos adire cruciatus corporis, quam lege Dei æterna munitum honestum justumque violare.

Thesis IX.

Quamvis constare possit, quid de necessitate sit constituendum, si res mihi est cum hominibus aliis, statusque est vel naturalis, vel quasi naturalis, ubi ad opem magistratus confugere non licet, ex iis, quæ supra diximus. Videndum est tamen porro quid quantumque isto in casu concedat necessitas. Ad distinctam autem hujus quæstionis decisionem facere putat Pufendorfius discrimen inter præcepta affirmativa & negativa. Sic definit illa, ut requirant

=== p026_pdf026_S ===
[REDAKTION: Tryckt s. 22]

ad actus exercitium occasionem, facultatem & materiam agendi. (s) quæ ubi desunt, intelligitur, eorum obligationem exspirare, cum impossibilium nulla sit obligatio; eaque exceptionem summæ necessitatis admittere intelliguntur: quandoquidem sponte facta vitæ jactura humanæ infirmitati pro impossibili habeatur. Hinc si ipse in aquis pericliter, non teneor alteri cum meæ vitæ certo discrimine opem ferre. Ceteris enim paribus, sibi proximum esse licebit. Huc illud Ciceronis pertinet, (t) ut si constitueris te cuipiam advocatum in rem præsentem esse venturum, atque interim graviter ægrotare filius cœperit, non sit contra officium, non facere quod dixeris. Non vero putandum est qua vim obligandi esse inter illa duo discrimen, qvum omne præceptum juris naturalis sit veritatis æternæ, & obliget

[ORIGINALNOT T-N17 | (s)] Puf. J. N. & g. l. 2. c. 6. §. 2.
[ORIGINALNOT T-N18 | (t)] Off. l. 1. c. 10.

=== p027_pdf027_S ===
[REDAKTION: Tryckt s. 23]

semper, sed affirmativa ut loqvuntur Scholastici non obligant ad semper, id est non obligant omnes homines, nec omni momento. v. gr. cole parentes, da eleemosynas. Negativa vero omnes, & omni tempore obligant, e. g. neminem læde. Hæc illi: qui existimant ideo faciliora, quæ serventur, esse negativa, quia possumus uno eodemque momento vel mille actus diversissimos omittere; non nisi unum committere: ex quo sequi videtur, necessitatis excusationem potius locum habere in committendo, deficientibus iis, quæ ad committendum requiruntur, quam in omittendo. Sed quæ philosophia subtilior est, & an per eam admodum proficiamus in quæstione proposita, ideo dubitari potest, quia vis obligandi est eadem, ut diximus: omne etiam præceptum affirmativum virtualiter continet negativum, ut honestum est faciendum,

=== p028_pdf028_S ===
[REDAKTION: Tryckt s. 24]

inhonestum non faciendum; quia deniqve illud ipsum negativum, præceptum; nemo lædendus, manifeste hanc admittit explicationem, damnum alteri aut rebus alterius illatum non vacare culpa, nisi ipsa te ad id impulerit necessitas, quare a juris naturalis scriptoribus a crimine liberatur, qui alteri inter naufragium periclitanti tabulam, quæ non nisi uni ferendo par est, eripit: & qui fugiendo percussorem in angustiis claudum, infantem, vel alium conculcaverit. (Vid. Thomasius) x) Læsit uterque sed quia necessitate adactus, non usus consilio læsit, excusatur.

Thesis X.

Illud restat, ut videamus quibus ex caussis necessitas incolumitatis nostræ nobis jus concedat in res alienas. Ponatur talis casus: si quis ex naufragio nudus, & sine omni commeatu, ejectus fuerit in insu-

[ORIGINALNOT T-N19 | (x)] Lib. 2. c. 1. §. 161, 162.

=== p029_pdf029_S ===
[REDAKTION: Tryckt s. 25]

lam, ubi ab hominibus, omni re abundantibus, neque prece, neque promissa opera, neque aliter tantum impetrare possit, quo corpus ab aëris injuria defendat, vel vitam sustentet: de tali homine quæritur, sit ne illi potius pereundum, quam tentandum, an dolo denegantibus eripere possit, quo inopiam levet? Quæritur inquam, an liceat tali opulentis illis tantum auferre, ut famem & frigus a se depellere, queat, sine culpa & crimine? Alii casum talem constitutis Civitatibus, non dabilem, ut loqvuntur, esse existimant. Sed accuratius considerata conditione humana, dari posse, quilibet deprehendet. Sed quibus de caussis licitum sit, diversæ sunt diversorum sententiæ. Grotius y) existimat hic riviviscere jus illud pristinum rebus utendi, tanquam si communes mansissent, caussam hanc addit; quod res omnes in dominos distinctæ, cum beni-

[ORIGINALNOT T-N20 | y)] J. B. & P. l. 2. c. 2. § 6.

=== p030_pdf030_S ===
[REDAKTION: Tryckt s. 26]

gna quadam receptione primitivi juris videantur. Quare ex Grotii sententia homines distincta rerum dominia Introduxisse putabuntur, hac lege, ut vellent in rerum proprietatibus casum necessitatis exceptum. A Grotio dissentit Pufendorfius, primum, quia si per necessitatem primæva rerum communio redit, jam æquale per eam evadit jus rerum domini & alterius cujuscunque necessitate pressi. Deinde non esset necessaria restitutio, quam fieri tamen debere censet Grotius. (s) quod jus hic non fuisset plenum, sed restrictum cum onere restituendi, ubi necessitas cessaret. Tandem oportuisse dicit Grotium, discrimen facere inter eos, qui sua culpa miseri facti, qui non, atque repetit porro Pufendorfius (t) jus illud necessitatis ex humanitate, quæ licet imperfectæ sit obligationis; fit tamen, accedente necessitate, perfectæ, &

[ORIGINALNOT T-N21 | (s)] L. c. §. 9.
[ORIGINALNOT T-N22 | (t)] l. c. §. 6.

=== p031_pdf031_S ===
[REDAKTION: Tryckt s. 27]

concludit in hunc modum: domini jus in rem suam non exspirasse per alterius necessitatem, sed ipsum sponte eam alteri debuisse concedere gratis, aut accepto pretio, aliave pensatione. Nobis evidentior videtur philosophia Pufendorfii, quia secundum hypothesin Grotianam non potiori jure in rem suam uteretur dominus eadem calamitate oppressus, quam alius; quod rationi omnino contrarium est. Unde, inquit Wernherus l. c. §. 12. illud quoque consequitur, hujusmodi contrectationem furti nomine venire haud posse: neque enim lucrifaciendi animus, qui in furto proprie sic dicto requiritur, eo casu adesse intelligitur, quo quis extremæ necessitati consulit, & vitæ periculum declinatum cupit, adde sis cetera. Ego hic pedem figo, & te B. lector majorem in modum rogo, velis hos, quamvis leves, cona-

=== p032_pdf032_S ===
[REDAKTION: Tryckt s. 28. Trycket har dittografin "cona-" / "natus" över sidgränsen för ordet "conatus".]

natus tuo favore benigne fovere, atque tenuitatem ingenii mei in hisce arduis atque sublimibus rebus prope defatigati candida erigere interpretatione.

S. D. G.

=== p033_pdf033_S ===
[REDAKTION: Gratulationsskrift 1 (prosa), onumrerad sida, början]

Reverendo atq; Præstantissimo
Juveni
DN. ANDREÆ BERGIO,
De
CASU NECESSITATIS
disputanti,
Amico optimo,

Nobis exactiori trutina naturam nostram perpendentibus, non pauca in ea, in admirationem nos rapientia, occurrunt: Inter illa non momenti minimi est consideratio Casuum Necessitatis, quibus multoties nos mortales subjecti, ea committimus, quæ alioquin vetante lege, non committeremus.

Quam materiam multis obnoxiam controversiis, qvum Tu, amicissime BERGI, Tibi tractandam sumseris; non potes non bonorum omnium mereri applausum. Præter cetera enim dicturus es, quid loci habeat necessitas in iis, quæ Legibus vel Divinis vel huma-

=== p034_pdf034_S ===
[REDAKTION: Gratulationsskrift 1 (prosa), onumrerad sida, fortsättning]

nis subsunt: etiam an locum inveniat in officiis Deo debitis, & quousque ejus se extendat vis, si cum aliis res sit.

Quare non est instituti mei, ut ego de hisce vel verbo agam: Sed in sinu gaudeo, & Tibi egregios Tuos profectus impense gratulor. Macte, mi BERGI, diligentia, quam studiis non adhibuisti vulgarem: Macte eruditione; & sacrum munus, cui initiatus es, in Dei gloriam & emolumentum Ecclesiæ orna: ut habeant Parentes Tui Carissimi Filium, senectutis solatium, cognati & amici Tui omnes vitæ & consvetudinis socium pulcherrimum, quo fruantur diutissime.

ita applaudere voluit
ANDREAS Ståhle
O-Goth.

=== p035_pdf035_S ===
[REDAKTION: Gratulationsskrift 2 (latinsk hexameterdikt), onumrerad sida]

Ad
Reverendum Dominum
RESPONDENTEM
popularem & amicum integerimum
De CASU NECESSITATIS
erudite disserentem.

Ardua Parnassi qui culmina scandere gestit,
Ingeniumqve suum divinæ Palladis arte
Exornare cupit, contemnere & ille labores
Debet, & assiduo patiens sufferre molesta.
His numerandus eris, longe Dulcissime BERGI,
Singula qui vincis, multo superasqve labore,
Ingeniiqve tui sistis monumenta venusta.
Cultori, credas, tribuet sua præmia Pallas:
Dum pulcra ex merito tua cinget tempora laurus.

Hæc gratulabundus
adposuit
JOH. Kiönsberg
O-Goth.

=== p036_pdf036_S ===
[REDAKTION: Gratulationsskrift 3 (grekisk vers), onumrerad sida. Högermarginalen är lätt beskuren i inbindningen.]

Viro Juveni,
Reverendo atq; Pereximio,
Dn. AND: BERGIO,
Cum Egregiam Dissertationem
De CASU NECESSITATIS
publici juris faceret,

Μαψ’ ὑγιεῖς βουλὰς μεθέπεσθαι καρτέρ’ ἀνάγκη
Ἤνωξ’, ὡς κραδίην καταμάρψῃ ποικιλόμητιν·
Κἂν δε βροτοῖς μηδὲν πέπ[OSÄKER: T-P36-01; nött bokstav i trycket, sannolikt ρ i πέπρωτό κε]ωτό κε, φίλτατε Βέργε
Σοίγε πόρεν θεὸς ἐλπίδα πάντα καλῶ[OSÄKER: T-P36-02; slutbokstav beskuren i ryggmarginalen, sannolikt ς i καλῶς] τελέσαθαι.

ita sincero adfect[u]
adplausit
MAG: BORÆNIU[S]
O Goth.
```
