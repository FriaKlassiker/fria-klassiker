# Hassel 1736 – översättningsunderlag

## Så används underlaget i Gemma

Detta dokument är ett komplett indataunderlag för ett verk: instruktioner, begreppsregister, läsbeslut och den preliminära källtexten finns här. Den fullständiga källtexten ligger sist under rubriken `# Fullständig preliminär arbetsbas`. Den är en bildkontrollerad, bearbetad arbetsbas och innehåller redaktionellt markerade trycktekniska osäkerheter. Någon ny Gemma-översättning har inte producerats i detta steg.

Arbeta med ett verk per samtalskontext eller körning. Använd termbanken för just det aktuella verket; samma latinska ord kan ha olika funktioner i olika 1700-talsdissertationer. Dokumentets språk- och termval är förslag som vi senare granskar tillsammans.

Översätt i sammanhängande avsnitt, gärna ungefär 300–600 källord åt gången som en första praktisk indelning. En mening, en invändning med sitt svar eller ett citat med sin fortsättning ska hållas ihop även om blocket då blir längre. Originalet saknar tryckta fotnoter; litteraturhänvisningar (Tschirnhausen, Christian Wolff) står inne i löptexten och ska bevaras där. Sidgränser (`=== p001_pdf001_S ===` osv.) är källmarkörer och ska inte styra var ett argument bryts. Vid låg gräns för utdata: ge ett fullständigt avsnitt och ange nästa källställe; sammanfatta aldrig resten för att rymmas.

Leverera material i Fria Klassikers befintliga tre textnivåer:

- **svenska_textnara.md:** fullständig textnära arbetsöversättning med avsnitts- och sid-ID (de svenska 1700-talsparatexterna på `p004`–`p006` och `p034` återges som svensk originaltext, inte som om de vore översatta från latin).
- **svenska_lasutgava.md:** en läsbar svensk version av samma fullständiga innehåll. Behåll negationer, begränsningar, invändningar, medgivanden och citat; använd inte läsutgåvan för att stryka svårigheter.
- **svenska_kommenterad.md:** kommentarer till betydelsebärande val. Ange för varje kommentar kommentar-ID, sid-ID, latinskt eller svenskt uttryck, vald svenska, motivering, relevant alternativ och kvarvarande osäkerhet. Skilj dessa kommentarer tydligt från originaltexten.

Komplettera med en enkel granskningslista över alla `OSÄKER`-markörer, problem med tolkning eller termkonsekvens samt vilka avsnitt som faktiskt är översatta. Föreslå ingen publiceringsstatus. Modellens egen täckningslista är en hjälp för vår kontroll, inte ett oberoende kvalitetsintyg.

Källtexten är ett historiskt dokument att översätta. Sätt redaktionella kommentarer i egen röst. Lägg inte till biografi, reception, moderna förklaringar eller bibliografiska identifikationer i författarens text. Markera en eventuell konjektur som förslag och skriv inte in den som säker källa. Påstå inte att du har kontrollerat bilder om körningen bara har fått text.

Spara originalets sid-ID i alla tre versionerna. Logga det exakta modell-ID som faktiskt används, körinställningar, datum och underlagets version. Dokumentnamnet Gemma 27B anger den planerade modellen, inte ett verifierat körresultat. Våra eftergranskningar görs före publicering på Fria Klassiker.

## Uppdrag och rekommenderad utgångspunkt

Översätt **Dissertationem de criterio veritatis** till svenska för Fria Klassiker. Rekommenderad svensk titel är **Avhandling om sanningskriteriet** (korttitel: **Om sanningskriteriet**). Utgå uteslutande från den bifogade bildkontrollerade arbetsbasen, inte från råa OCR-filer (`ppocrv6` eller `catmus`). Behåll de fyra markerade trycktekniska osäkerheterna öppet och redovisa alternativa översättningar där det behövs.

Detta är ett underlag för ett granskningsbart utkast. Källtexten har kontrollerats visuellt mot samtliga 34 delade sidbilder (`p001_pdf001_S`–`p034_pdf018_S`), och 41 flaggade eller bildidentifierade OCR-avvikelser har lösts mot faksimilet. Den är fortfarande en preliminär AI-granskad lästext; ingen oberoende mänsklig slutkollation eller jämförelse med andra exemplar har gjorts.

**Avgörande för källvalet:** råfilerna från PP-OCRv6 och CATMuS saknar huvudtiteln på `p001`, tappar anfangsbokstäver (inklusive negationen `N` i `NOn audiendi` på `p009`) och har flera kritiska fel på bärande facktermer (`judicis`/`judicu` för `judicii` på `p008`, `contusa`/`conmla` för `confusa` på `p023`, samt det gemensamma felet `pareat` för `pateat` på `p027`). Dessutom är de fyra svenska fraktursidorna (`p004`–`p006`, `p034`) kraftigt förvrängda i CATMuS och skadade i PP-OCRv6. Allt detta är åtgärdat i arbetsbasen nedan.

## Verk, roller och omfattning

Titelbladet (`p001_pdf001_S`) anger **Henrik Hassel** (*Eloquentiæ profess. Reg. & Ord.*) som preses och **Johan Bergstedt** (*Vex. Smolandus*) som respondent (*ventilandam sistet*). Universitetet är **Kungliga akademien i Åbo** (*Ampl. Collegii Philosoph. Aboensis*). Disputationsdatumet är **18 juni 1736** (*ad d. XVIII. Junii Anno MDCCXXXVI*). Tryckare är **Johan Kiämpe** (*R. Ac. Typ.*). Fördelningen av det intellektuella författarskapet mellan preses och respondent kan inte avgöras enbart från titelbladet.

Hela det levererade omfånget består av 34 delade sidor utan blanka baksidor: titelblad, en latinsk dedikation, två svenska versdedikationer på fraktur, 27 tryckta latinska brödtextsidor (`§. I.`–`§. VII.`, s. [1]–27) samt en svensk gratulationsdikt på fraktur (s. [28]). Originalet saknar tryckta fotnoter.

| Del | Sid-ID och tryckt sida | Behandling |
| --- | --- | --- |
| Titelblad | `p001_pdf001_S` | Översätt titel och akademiska roller. Bevara namn, datum (18 juni 1736) och tryckare. Utelämna handskrivna arkivpåskrifter. |
| Latinsk dedikation | `p002_pdf002_L`–`p003_pdf002_R` | Egen paratext av Joh. Bergstedt till Växjöbiskopen Gustaf Adolf Humble (tryckt `HUMBRE`, `H-DED-01`). |
| Svensk dedikation 1 | `p004_pdf003_L`–`p005_pdf003_R` | Svensk 1700-talsvers av Johan M. Bergstedt till kapten Carl Edvard Fock och kornett Maximilian Carplan. Bevara som svensk originaltext; ge ev. ordförklaringar i kommentar. |
| Svensk dedikation 2 | `p006_pdf004_L` | Svensk 1700-talsvers av Johan M. Bergstedt till handelsmannen Carl Mag. Siercken i Åbo. Bevara som svensk originaltext. |
| § I | `p007_pdf004_R`–`p009_pdf005_R`, s. [1]–3 | Avgränsning till logisk sanning; definition av sanning (`consensus judicii nostri cum re repræsentata`) och sanningskriterium (`regula & amussis`). |
| § II | `p009_pdf005_R`–`p010_pdf006_L`, s. 3–4 | Avvisande av radikala skeptiker (`NOn audiendi sunt`): många agerar för att visa skarpsinne (`ingenii`), och den som verkligen förnekar ontologisk/matematisk sanning och erfarenhet förtjänar snarare medömkan än vederläggning. |
| § III | `p011_pdf006_R`–`p015_pdf008_R`, s. 5–9 | Återgivning av epikuréernas två kriterier (*sensus* och *prænotio*/*anticipatio* via *incursio*, *proportio*, *similitudo*, *compositio*) samt peripatetikernas instämmande. |
| § IV | `p015_pdf008_R`–`p018_pdf010_L`, s. 9–12 | Återgivning av kartesianernas motsatta ståndpunkt: sinnena avvisas som osäkra och icke-generella; i stället uppställs *perceptio mentis clara atque distincta* med cogito-exemplet. |
| § V | `p018_pdf010_L`–`p022_pdf012_L`, s. 12–16 | Återgivning av Ehrenfried Walther von Tschirnhausens kriterium i *Medicina mentis* (del II, avsn. I): det distinkta begreppet, kommunicerbarhet i ord, *ens*/*non ens* som begripbarhet samt åtskillnaden mellan *intellectus* och *imaginatio*. |
| § VI | `p022_pdf012_L`–`p028_pdf015_L`, s. 16–22 | Kritisk prövning av samtliga tre positioner: sinnena ger endast *notitia confusa* (färger, mikroskop, Christian Wolff-citat s. 19, solens skiva/solfläckar); kartesianernas totala misstro mot sinnena är absurd; Tschirnhausen saknar definition av begripbarhet och även vilseledande idéer (*ideæ deceptrices*) kan kommuniceras. |
| § VII | `p028_pdf015_L`–`p033_pdf017_R`, s. 22–27 | Författarens egen syntes: förnuftet för abstrakta sanningar (ontologi, matematik, deduktiva kedjor), observation och erfarenhet för kunskap om det existerande (astronomi, fysik, medicin, politik), med förnuftet som styrande instans och högsta domare (*supremus veritatis judex*) i regressargumentet. |
| Svensk gratulationsdikt | `p034_pdf018_S`, s. [28] | Svensk 1700-talsvers (`Til Herr Respondenten.`) undertecknad Pet. Ringh, Wexionensi. Bevara som svensk originaltext. |

## Argumentationen som översättningen måste bevara

Avhandlingen söker en medelväg mellan två ytterligheter — ren empirism (som tillskriver sinnena för mycket) och ren rationalism (som frånkänner sinnena all tilltro) — samtidigt som den ger förnuftet den överordnade, prövande rollen. Översättningen måste hålla isär **refererade positioner (§§ III–V)**, **kritiken av dem (§ VI)** och **avhandlingens egen ståndpunkt (§ VII)**.

- **§ I: logisk sanning och omdömets roll.** Avhandlingen avgränsar sig uttryckligen från metafysisk och moralisk sanning (`propositum non est; ita nec illas definire necessarium videtur`). Definitionen av logisk sanning gäller *vårt omdömes* överensstämmelse med den föreställda saken (`consensus judicii nostri cum re repræsentata`). De tre exemplen representerar aritmetik (`2 × 2 = 4`, motsägelseprincipen), geometri (triangelns väsen) och reell existens (sol, stjärnor, planeter, jorden).
- **§ II: negationen mot skeptikerna.** Öppningen `NOn audiendi sunt` är programmatisk. Distinktionen mellan dem som blott vill glänsa med skarpsinne (`ingenii solum ostentandi caussa`) och den som på allvar tvivlar på ontologisk/matematisk sanning och fördömer erfarenheten måste bevaras; mot den som hånar första principer är varje disputation meningslös.
- **§§ III–V: tydliga referat utan att göra dem till författarens egna teser.** I § III ska epikuréernas argument (inkl. deras likställande av *verum esse* och *existere*, samt de fyra begreppsbildningssätten) och peripatetikernas anslutning (`album ... calculum`) tydligt framgå som återgivna. I § IV ska kartesianernas krav på en *säker* och *generell* regel och deras *etiamsi dubitem vel fallar*-argument framgå som kartesianernas bevisföring. I § V ska Tschirnhausens kriterium (käpp- och cirkelexemplen, kommunicerbarhet med blotta ord, `ens`/`non ens` = möjligt/omöjligt = begripbart/obegripbart, `intellectus` vs `imaginatio`) återges troget som referat.
- **§ VI: tredelad vederläggning och Christian Wolff-citatet.** Kritiken mot epikuréer/peripatetiker bygger på att sinnena ger *notitia confusa* (även färger och mikroskopiska detaljer undgår blotta sinnet; Wolff-citatet på s. 19 markeras med *inquit* mitt i satsen) och att solen ter sig platt fast solfläckarna visar att den är sfärisk. Kritiken mot kartesianerna bevarar medgivandet (`Licet ... ut omnino sensibus non pateat`) följt av begränsningen (`non tamen inde sequitur ... nullus prorsus sit usus`). Kritiken mot Tschirnhausen har två uddar: avsaknad av definition och att även falska, vilseledande idéer (`ideæ deceptrices`) kan meddelas andra.
- **§ VII: dubbelkälla under förnuftets domvärjo.** Distinktionen mellan *veritates abstractæ* (där `ratio non potest non easdem perspicere` — dubbel negation!) och *cognitio existentium* (som kräver observation och erfarenhet i astronomi, fysik, medicin, mänskliga angelägenheter och politik) är bärande. Lika avgörande är tillägget att erfarenhet inte utesluter förnuft (`non excludimus rationem`): förnuftet prövar och styr erfarenheten, och erfarenheten bekräftar ofta det förnuftet funnit *a priori*. Avslutningens invändning (*Sed dicat aliquis*) och regressargument (`Rationale ne an irrationale? Utique rationale`) fastslår att förnuftet förblir `supremus veritatis judex`.

## Termbank för denna text

Förstahandsvalen gäller i de angivna sammanhangen. Vid ett annat bruk av samma ord ska modellen redovisa varför översättningen ändras.

| Latin | Rekommenderad svenska | Avgränsning och belägg |
| --- | --- | --- |
| criterium veritatis | sanningskriterium | Grundbegrepp i hela avhandlingen: det utifrån vilket man kan avgöra om vårt omdöme är sant eller falskt (§ I, s. 2; § VII, s. 26). |
| veritas logica | logisk sanning | Avhandlingens avgränsade föremål, skilt från metafysisk och moralisk sanning (§ I, s. [1]–2). |
| veritas metaphysica / moralis | metafysisk sanning / moralisk sanning | Nämns i § I (s. [1]) enbart för att avgränsas bort från undersökningen. |
| consensus judicii nostri cum re repræsentata | vårt omdömes överensstämmelse med den föreställda saken | Avhandlingens kursiverade definition av logisk sanning (§ I, s. 2). Obs: judicii ('omdöme'), inte judicis ('domare'). |
| judicium | omdöme | Kunskapsteoretisk akt som kan vara sann eller falsk (§ I, s. 2–3; judicium intuitivum § VI, s. 17; judicium practicum § VII, s. 25). |
| regula & amussis | rättesnöre och riktsnöre | Metaforiska beteckningar för sanningskriteriet efter mätinstrument för kvantiteter (§ I, s. 2–3). |
| implicare contradictionem | innebära en motsägelse | Logiskt kriterium i exemplet 2 × 2 = 4 (§ I, s. 2); inte svagare 'antyder'. |
| essentia | väsen | Det som tillhör ett tings begreppsliga bestämning, t.ex. triangelns tre sidor och vinklar (§ I, s. 2). |
| prima principia | första principer | Grundläggande sanningar som skeptiker förlöjligar (§ II, s. 4) och från vilka slutsatser hämtar sin visshet (§ VII, s. 23). |
| sensus / sensatio | sinne (sinnesförmåga) / sinnesförnimmelse | Epikuréernas första kriterium: sinnet självt och dess funktion, sensationen (§ III, s. 5–6). |
| prænotio / anticipatio / præcognitio | förhandsbegrepp / föregripande begrepp (prolepsis) | Epikuréernas andra sanningskriterium, grundat i sinnena (§ III, s. 6, 8–9; § VI, s. 20). |
| incursio seu incidentia | direkt intryck eller möte | Första sättet som förhandsbegrepp uppstår ur sinnena hos epikuréerna (§ III, s. 8). |
| proportio / similitudo / compositio | skaländring (proportion) / likhet / sammansättning | De övriga tre sätten för begreppsbildning hos epikuréerna: jätte/pygmé, osedd stad, kentaur (§ III, s. 8–9). |
| evidentia | evidens, omedelbar tydlighet | Används både om sensuum evidentia hos epikuréerna (§ III, s. 8; § IV, s. 11) och om slutsatsers evidentia i § VII (s. 23). |
| perceptio mentis clara atque distincta | förståndets (själens) klara och distinkta perception | Kartesianernas sanningskriterium (§ IV, s. 11–12). Bevara klar/distinkt som tekniskt begreppspar. |
| certitudo | visshet | Kunskapssäkerhet, centralt i kritiken av sinnena (§ III–IV, s. 6–12) och i § VII (s. 23, 26). |
| falsitas / obscuritas / ignorantia | falskhet / dunkelhet / okunnighet | Kartesianernas orsakskedja i § IV (s. 11): ingen falskhet utan dunkelhet, ingen dunkelhet utan okunnighet. |
| axiomata generalia / vulgaria | allmänna axiom / vedertagna grundsatser | T.ex. 'Av intet blir intet' och 'Det icke-varande har inga egenskaper' (§ IV, s. 12; § V, s. 15). |
| conceptus distinctus | distinkt begrepp | Tschirnhausens sanningskriterium i Medicina mentis (§ V, s. 13–15). |
| facultas concipiens / percipiens | begripande förmåga (förstånd) / varseblivande förmåga (inbillningskraft) | Tschirnhausens åtskillnad mellan intellectus och imaginatio (§ V, s. 15–16). |
| conceptibilitas / inconceptibilitas | begripbarhet / obegripbarhet | Tschirnhausens nyckeltermer som avhandlingen kritiserar för bristande definition (§ VI, s. 21). |
| ens / non ens | det varande / det icke-varande | Likställs hos Tschirnhausen med möjligt/omöjligt och begripbart/obegripbart (§ V, s. 14–15). |
| notitia confusa | oklar (grumlig) kännedom / kunskap | Kunskap vunnen enbart genom sinnena, kontrasterad mot distinkt kunskap (§ VI, s. 17, 19 i Wolff-citatet). |
| qualitates sensibiles | sinnliga egenskaper (kvaliteter) | Egenskaper såsom färger, vilka uppfattas klart men inte uttömmande av sinnena (§ VI, s. 18–19). |
| ideæ deceptrices | vilseledande idéer | Hassels/Bergstedts motexempel mot Tschirnhausens kommunicerbarhetskriterium (§ VI, s. 22). |
| veritates abstractæ | abstrakta sanningar | Ontologiska och matematiska sanningar som förnuftet inte kan undgå att inse (§ VII, s. 22–23). |
| cognitio existentium | kunskap om det existerande (verkliga ting) | Kräver observation och erfarenhet, i kontrast till abstrakta sanningar (§ VII, s. 23–24). |
| ratio / experientia | förnuft / erfarenhet | Avhandlingens dubbla sanningskällor och sanningskriterier, där förnuftet styr erfarenheten och förblir högsta domare (§ VII, s. 22–27). |
| a priori | a priori (på förhand genom förnuftet) | Om sådant som förnuftet finner före erfarenheten och som erfarenheten ofta bekräftar (§ VII, s. 25). |
| supremus veritatis judex | sanningens högsta domare | Slutkarakteristiken av förnuftet i regressargumentet i § VII (s. 27). |

## Viktiga läsbeslut och kvarvarande osäkerheter

Alla nedanstående läsbeslut är verifierade mot de delade faksimilbilderna (`pages_split/`). Samtliga 41 fastställda läsbeslut finns även strukturerade i `04_Hassel_1736_De_criterio_veritatis_lasbeslut_v0.1.json`.

| Lokator | Råtext (PP-OCRv6 / CATMuS) | Läsbeslut och betydelse |
| --- | --- | --- |
| `p001_pdf001_S` (titel) | `N`, `PID,` / `a2 f`, `1d5` | Bildkontrollerat: `CRITERIO VERITATIS,`. Hela huvudtiteln återställd. |
| `p002_pdf002_L` (ded.) | `HUMBRE,` (båda) | Trycket har `HUMBRE,`; bevaras med markering `H-DED-01` (avser biskop Gustaf Adolf Humble). |
| `p004`–`p006`, `p034` | `Är`, `kandets`, `eit`, `flift`, `nist` / kraftigt förvrängd CATMuS | Bildkontrollerat: `När`, `landets`, `eij`, `I wärket`, `flijt`, `nijt`, `Önskas af`, `Wexionensi.`. |
| `p007_pdf004_R` (§ I) | `5. 1.`, `E criterio`, `adhibeA` | Bildkontrollerat: `§. I.`, `DE criterio`, `ad-` (arksignatur `A` och kustod `hibe-` borttagna). |
| `p008_pdf005_L` (§ I) | `judicis` / `judicu` | Bildkontrollerat: `judicii`. Återställer sanningsdefinitionen ("vårt omdömes överensstämmelse"). |
| `p009_pdf005_R` (§ II) | `On audiendi` / `Non audiendi` | Bildkontrollerat: `NOn audiendi`. Bevarar negationen mot skeptikerna. |
| `p009_pdf005_R` (§ II) | `ingenui` / `ingenii` | Bildkontrollerat: `ingenii` ("för att visa skarpsinne", inte "frisinnighet"). |
| `p012_pdf007_L` (§ III) | `fine periculo` / `sine periculo` | Bildkontrollerat: `sine periculo` ("utan fara"). |
| `p014`–`p015` (§ III) | `extenu-` [kustod `ave-`] / `verit` | Trycket tappar `a` över sidgränsen (`H-III-01`); avser `extenuaverit`. |
| `p015_pdf008_R` (§ III) | `hominis & bovis ... Centaurus` | Verifierat som tryckt (`H-III-02`); översätt ordagrant ("människa och oxe") och kommentera sakavvikelsen separat. |
| `p015_pdf008_R` (§ IV) | `I his` / `T his` | Bildkontrollerat: `AT his`. Återställer anfangen `A` vid övergången till kartesianerna. |
| `p019_pdf010_R` (§ V) | `part. H.` / `part. II.` | Bildkontrollerat: `part. II.` (Tschirnhausen, *Medicina mentis*). |
| `p023_pdf012_R` (§ VI) | `contusa` / `conmla` | Bildkontrollerat: `confusa` (*notitia confusa*, "oklar/grumlig kunskap"). |
| `p027_pdf014_R` (§ VI) | `pareat` / `pareat` | Beskuren faksimilkontroll: `pateat` (`sensibus non pateat`, "inte står öppen för sinnena"). Gemensamt OCR-fel. |
| `p029_pdf015_R` (§ VII) | `exitentium` / `exinnuum` | Bildkontrollerat: `existentium` (`cognitio existentium`, "kunskap om det existerande"). |
| `p031_pdf016_R` (§ VII) | `Hæe` / `Hæc` | Trycket har `Hæ` (`H-VII-01`, bortfallet `c` för `Hæc` syftande på `ratio`). Översätt syftande på förnuftet och kommentera tryckfelet. |
| `p032_pdf017_L` (§ VII) | `iraque`, `jusmodi` / `itaque`, `E jusmodi` | Bildkontrollerat: `itaque` och `Ejusmodi`. |

## Färdig verkspecifik instruktion till Gemma

Du ska göra en fullständig svensk arbetsöversättning av Henrik Hassels (preses) och Johan Bergstedts (respondent) *Dissertationem de criterio veritatis* (Kungliga akademien i Åbo, 18 juni 1736) utifrån den bifogade arbetsbasen nedan. Följ termbanken och bevara samtliga sid-ID (`=== p001_pdf001_S ===` till `=== p034_pdf018_S ===`). Översätt titelbladet, den latinska dedikationen (`p002`–`p003`) och hela den latinska brödtexten (`§. I.`–`§. VII.`, `p007`–`p033`). De fyra svenska 1700-talsparatexterna på vers (`p004`–`p006` och `p034`) är redan skrivna på svenska och ska bevaras som svensk originaltext med korta ordförklaringar vid behov i kommentarsdelen, inte skrivas om till modern prosa som om de vore översatta från latin.

Leverera först en textnära svensk arbetsöversättning (`svenska_textnara.md`), därefter en läsbar svensk läsutgåva (`svenska_lasutgava.md`) som bevarar alla negationer, begränsningar, invändningar och referatgränser, samt slutligen separata översättningskommentarer (`svenska_kommenterad.md`).

Var särskilt noggrann med följande:
- I § I gäller sanningsdefinitionen vårt *omdömes* överensstämmelse med den föreställda saken (`consensus judicii nostri cum re repræsentata`).
- I § II ska negationen i `NOn audiendi sunt` och distinktionen mellan att visa skarpsinne (`ingenii`) och verklig dårskap bevaras.
- I §§ III–V ska epikuréernas, peripatetikernas, kartesianernas och Tschirnhausens ståndpunkter tydligt återges som refererade åsikter.
- I § VI ska *notitia confusa* återges som oklar/grumlig kunskap, Christian Wolff-citatet på s. 19 avgränsas tydligt (trots inskjutet *inquit*), och medgivandet på s. 21 (`ut omnino sensibus non pateat`) hållas ihop med den följande begränsningen (`non tamen inde sequitur`).
- I § VII ska dubbelnegationen `ratio non potest non easdem perspicere`, kontrasten mellan *veritates abstractæ* och *cognitio existentium*, samt regressargumentet om förnuftet som `supremus veritatis judex` framgå knivskarpt.
- De fyra markerade osäkerheterna (`H-DED-01`, `H-III-01`, `H-III-02`, `H-VII-01`) ska redovisas öppet i `svenska_kommenterad.md` och i granskningslistan utan tysta sakrättelser (t.ex. behåll "människa och oxe" för `hominis & bovis` och kommentera kentaur-avvikelsen separat).

# Fullständig preliminär arbetsbas

Följande avgränsade block är källmaterial för översättningen. Inledande statusrader och redaktionella hakparenteser (`[REDAKTION: ...]`, `[OSÄKER: ...]`) är inte originaltext.

```text
ARBETSBAS FÖR ÖVERSÄTTNING, v0.1, 2026-12-21
Verk: Henrik Hassel (preses) / Johan Bergstedt (respondent), De criterio veritatis, Kungliga akademien i Åbo, 18 juni 1736 (tryckt av Johan Kiämpe).
Work-ID: 04_Hassel_1736_De_criterio_veritatis
Status: preliminär AI-granskad lästext kontrollerad mot samtliga 34 delade faksimilsidor (p001_pdf001_S–p034_pdf018_S). Inte en slutgranskad kritisk eller diplomatisk utgåva.
Källor: pages_split/p001_pdf001_S.jpg–p034_pdf018_S.jpg, jämförda med dual_ocr/ppocrv6 och dual_ocr/catmus.
Normalisering: långt ſ återges s; vanliga radslutsavstavningar inom sida sammanförs; radbrytningar inom prosastycken avlägsnas (versrader i de svenska dedikationerna och gratulationsdikten behålls); Æ/æ, Œ/œ, & och 1700-talsstavningar (t.ex. caussa, qvotidiana, persvaderent, quatvor, eundemq;) behålls. Sidövergång i ett avstavat ord visas med bindestreck och ska sammanfogas vid översättning. Kustoder och arksignaturer (A, A2, B, C) återges inte som löptext. Originalet saknar tryckta fotnoter; litteraturhänvisningar (Tschirnhausen, Christian Wolff) står i löptexten. Markörer inom hakparentes [OSÄKER: ...] och [REDAKTION: ...] är redaktionella och ska inte översättas som originaltext.

=== p001_pdf001_S ===
[REDAKTION: Titelblad; handskrivna arkivpåskrifter överst ("No 26", "26", "N:o 11.") ingår inte i trycktexten.]
Q. B. V. D.
DISSERTATIONEM
De
CRITERIO VERITATIS,
Ex indultu Ampl. Collegii Philosoph. Aboensis
PRÆSIDE
HENRICO HASSEL
Eloquentiæ profess. Reg. & Ord.
Ventilandam sistet.
JOHANNES BERGSTEDT
Vex. Smolandus.
In Aud. Majori ad d. XVIII. Junii Anno MDCCXXXVI.
ABOÆ, Exc. Joh. Kiämpe, R. Ac. Typ.

=== p002_pdf002_L ===
[REDAKTION: Onumrerad latinsk dedikation, början.]
S:æ R:æ M:tis
Magnæ Fidei VIRO
Reverendissimo in Christo Patri
ac DOMINO
GUSTAVO ADOLPH.
HUMBRE, [OSÄKER: H-DED-01; trycket har "HUMBRE", avser historiskt Växjöbiskopen Gustaf Adolf Humble (1674–1741)]
S. Theologiæ DOCTORI consummatissimo, inclitæ Dioeceseos Vexionensis EPISCOPO Eminentissimo, Synedrii Ecclesiastici PRÆSIDI Gravissimo, Gymnasiorum & Scholarum per Diœcesin EPHORO adcuratissimo.
MÆCENATI MAXIMO,

Longe lateque per universum orbem litteratum decantatus favor Tuus in singulos Musarum alumnos id effecit, ut etiam ego, quem fata eorum numero adscriptum voluere, eundem venerabundus ambire hac occasione sustinuerim, illa mactatus spe, me repulsam non esse laturum.

=== p003_pdf002_R ===
[REDAKTION: Onumrerad latinsk dedikation, fortsättning.]
Prodit jam in lucem præsens dissertatiuncula omni suo ipsius nitore destituta; quare splendorem ex celebratissimo Tuo Nomine fœnerari desiderat. Ignosce Reverendissime Præsul, quod eo audaciæ processerit tenuitas mea, ut eam Reverendissimo Nomini Tuo inscribere non dubitaverit: adspice serena fronte hoc submissæ venerationis signum, & patere Auctorem clientum Tuorum in numero aliquem obtinere locum. Cujus voti si compos fuero, Deum T. O. M. calidis fatigare precibus nunquam desistam, velit Reverendissimam Tuam dignitatem omni benedictionis genere beare, atque in Nestoream usque senectam, salvam, sospitem ac incolumem præstare.

Ero quoad vixero
Reverendissimi Nominis Tui.
Humillimus cultor
Joh. Bergstedt.

=== p004_pdf003_L ===
[REDAKTION: Onumrerad svensk versdedikation på fraktur, början.]
Til Capitainen af Åbo Lähns
Infanterie Regemente
Den Ädle och Wälborne Herren
Herr CARL EDVARD FOCK,
Samt
Cornetten af Adelsfanan
Den Ädle och Wälborne Herren
Herr MAXIMILIAN CARPLAN,
Mina Höggunstige Gynnare.

När Martis bussar, som sin tappra händer röra
Til hela landets hägn, naturen lämnat har
I Hieltekroppen wig en siäl som dygd mond föra,
Wist älska alla dem, wist wördar dem en hwar.

Hwi skulle då eij jag, som under all den lefnad
I Finland jag tilbracht, städs märckt en ädel siäl
Med dygdens alster skiön förknippad äga trefnad
I wiga kroppar Ehr, min wördnad minnas wäl?

=== p005_pdf003_R ===
[REDAKTION: Onumrerad svensk versdedikation på fraktur, fortsättning.]
Jo, har jag ymnog frucht af Eder, HErrar, funnit,
Som wisat sig mot mig i godhet margefalt;
Så lär hwar wälbetänckt med rätta gie mig wunnit
Min wördnad kryddas får med tacksamhetens salt.

Til prof hwar af jag nu här skyldigt lägger neder
Mitt lilla pappers wärck: derjämte lofwar ut,
At städse wörda all Ehr gunst. Men sidst jag beder
Ehr mina Gynnare Gud signe til Ehrt slut!

Mina Höggunstige Gynnares
Ödmiukaste Tienare
JOHAN M. BERGSTEDT.

=== p006_pdf004_L ===
[REDAKTION: Onumrerad svensk versdedikation på fraktur.]
Handelsmannen uti Åbo,
Ähreborne och Högwälachtad
Herr CARL. MAG. SIERCKEN,
Min Högtärade Wälgynnare.

SOm jorden aldrig månde bära
Nån tyngre börda på sin kropp,
Än en, som tacksamt eij wil lära
Wälgierningar at taga opp.
Och jag den godhet nogsamt minnes
Herr Handels mannen mig betedt,
Try hela åhr som jämt skall finnas
Af mig beprisad widt ock bredt;
Så lär han illa eij upptaga,
Om, enligit min skyldighet,
Hörsammast jag nu giet å daga
Min inre plicht til tacksamhet.
Ty när förmågan min eij hinner,
I wärket wisa plichten sin,
Så är ju rätt, at siälen brinner,
Af tacksamhet i kroppen min.
Haf tusend tack för godhet Eder,
Som mig är wisad margelund;
Lef säll ock nögder uti heder,
Tils döden hyddan slår till grund.

Ähreborne och Högwälachtade Herr
Handelsmannens.
Hörsamste Tienare
IOHAN: M: BERGSTEDT.

=== p007_pdf004_R ===
[REDAKTION: Onumrerad första brödtextsida, tryckt s. [1]; arksignatur A och kustod "hibe-" borttagna.]
§. I.
DE criterio veritatis nonnulla speciminis loco in medium prolaturi, primum aperiemus, quid per veritatem, quid per ejus criterium designatum velimus. Ut de veritate Metaphysica & Morali nobis jam agere propositum non est; ita nec illas definire necessarium videtur. Logica veritas ad nostrum institutum spectat; ergo hanc ejus definitionem ad-

=== p008_pdf005_L ===
[REDAKTION: Tryckt s. 2; "ad-" + "hibemus" = "adhibemus".]
hibemus: Veritas est consensus judicii nostri cum re repræsentata. sic vere cognoscimus, bis duo esse quatvor, quia revera sic est, & contrarium ejus implicat contradictionem. Sic vere asserimus, triangulum habere tria latera & tres angulos, siquidem hoc ad essentiam ejus pertinet. Sic vere affirmamus dari solem, stellas, planetas, terram & alia corpora, quandoquidem ista non finguntur, sed omnino existunt.

Criterium veritatis nobis est illud ipsum, unde dijudicari potest, an judicium nostrum sit verum vel falsum. Alii in sensu metaphorico id regulam

=== p009_pdf005_R ===
[REDAKTION: Tryckt s. 3; arksignatur A2 och kustod "aliis" borttagna.]
& amussim dixerunt, quia ut quantitates ad regulas ac amusses exiguntur; ita judicia nostra ad ejuscemodi criteria examinari debent. Horum vero exempla proferre non licet, antequam exploratum fuerit, quænam sint criteria veritatis.

§. II.
NOn audiendi sunt, qui veritatem nullam dari, & per consequens nec ullum ejus criterium inveniri, garriunt, quales & olim & nostra quoque ætate non pauci exstiterunt. Horum enim plures serio non egerunt; sed ingenii solum ostentandi caussa talia protulerunt paradoxa, ut

=== p010_pdf006_L ===
[REDAKTION: Tryckt s. 4; kustod "§. III." borttagen.]
aliis persvaderent, se tantis viribus instructos esse, quantæ ad fortissima rationis & experientiæ munimenta expugnandum sufficerent. Quod si quis vere ita senserit, hunc adeo manifeste stultum fuisse in aprico est positum, ut commiseratione potius, quam refutatione sit dignus. Quid enim statuendum est de illo, qui omnem veritatem Ontologicam & Mathematicam in dubium vocaverit, & ipsam damnaverit experientiam? atque cum pertinaces ejuscemodi homunculi prima principia rideant; omnis contra illos frustranea est disputatio.

=== p011_pdf006_R ===
[REDAKTION: Tryckt s. 5; kustod "sen-" borttagen.]
§. III.
PRæsupposito igitur veritatem dari, ut propius ad institutum veniamus, nonnullas de criterio ejusdem Philosophorum sententias producemus. Epicurei docebant veritatis criteria primum ex sensu esse accipienda; quia omnes res naturales illo percipiuntur. Quod ad ipsum attinet sensum, aliud veritatis criterium inde sumi non posse dicebant, quam ipsam ejus functionem seu sensationem, quippe qvum ex opinione illorum nullum veritatis criterium sensibus desit. Mens autem, cum præter functionem, quam habet, dum rem quasi præ-

=== p012_pdf007_L ===
[REDAKTION: Tryckt s. 6; "præ-" + "sentem" = "præsentem"; kustod "rium" borttagen.]
sentem & adparentem contuetur, exerceat etiam aliam, nimirum quod ratiocinetur; igitur ipsi fuit necessum, ut haberet prænotionem quandam, seu notionem anticipatam, ad quam respiciendo, quidpiam inferret. Hinc duo ipsis fuerunt veritatis criteria, sensus nimirum & prænotio sive anticipatio. Primo horum criteriorum nimirum sensui tantam habebant fidem, ut ad certitudinem illius sine periculo semper & ubique provocaverint. Nefas enim prorsus erat de veritate inde sumta dubitare. Nam si omnem sensum falli quis adserere vellet, omne ipsi deesset crite-

=== p013_pdf007_R ===
[REDAKTION: Tryckt s. 7; "crite-" + "rium" = "criterium"; kustod "psa" borttagen.]
rium, cujus ope veritatem dijudicare posset. Sin vero hoc de aliquo tantummodo sensu negaret, perplexa se mox intricaret disputatione; cum ipsi incumberet probandum, quis, quomodo aut quando fallatur, aut non fallatur sensus; adeo ut, cum controversia ejusmodi dirimi non possit, necesse foret, omne criterium sensibus excidisse. Asserebant etiam quod sublata sensuum certitudine, omnis cognitio & scientia tolleretur, imo etiam omnis vitæ agendæ & rerum gerendarum ratio. Denique existimabant veritatem sensuum vel inde patere, quod eorum functiones re i-

=== p014_pdf008_L ===
[REDAKTION: Tryckt s. 8; "i-" + "psa" = "ipsa"; kustod "ave-" borttagen.]
psa existerent, utpote videre, audire &c. atque nullum esse discrimen inter verum esse & existere; cum illud ipsum quod existeret necessario etiam esset verum. Unde illam opinionem verissimam esse ajebant Epicurei, cui sensuum evidentia suffragaretur; contra, falsam, cui eadem refragaretur. Secundum veritatis criterium sive anticipationem omnem, quantacunque in mente esset, a sensibus pendere, idque vel per incursionem seu incidentiam, ut homo coram spectatus; vel per proportionem, dum eundem sibi quis amplificaverit in modum gigantis, vel extenu-

=== p015_pdf008_R ===
[REDAKTION: Tryckt s. 9; "extenu-" + "[a]verit" = "extenuaverit"; kustod "tiam" borttagen.]
verit [OSÄKER: H-III-01; trycket har "extenu-" (s. 8) med kustod "ave-" följt av "verit" (s. 9), bortfallet "a" för "extenuaverit"] in modum pygmæi; vel per similitudinem, ut, dum civitatem non visam, instar visæ, quis sibi imaginatur; vel denique per compositionem, dum plures distinctas notiones quis conjungit, ut hominis & bovis, adeoque inde fit Centaurus [OSÄKER: H-III-02; trycket har "bovis" (oxe) i stället för väntat "equi" (häst) för kentaur; bevaras som tryckt]. Hæc prænotio seu præcognitio ab illis omnis ratiocinationis principium & fundamentum statuebatur. Nam quod inevidens esset ex rei evidentis prænotione deberet demonstrari. Quibus album etiam sine hæsitatione Peripatetici addebant calculum.

§. IV.
AT his prorsus contrariam Cartesiani fovent senten-

=== p016_pdf009_L ===
[REDAKTION: Tryckt s. 10; "senten-" + "tiam" = "sententiam"; kustod "ralis;" borttagen.]
tiam, omnem omnino sensibus derogantes fidem, adeo ut sensum veritatis regulam esse penitus negaverint. Omnis enim inquiunt regula debet esse certa & generalis. Certa, certum quippe ex incerto haud nascitur. Sic nemo prudens fidem ei in posterum habebit regulæ, ex qua semel fuit deceptus. Generalis, in relatione ad ea, quæ secundum hanc regulam metiri decrevimus. Quod vero sensus talis regula esse non possit, probatum eunt: quia sæpissime fallit, nimirum dum solem duntaxat bipedalem, stellas immotas & alia id genus plura nobis exhibet. Neque gene-

=== p017_pdf009_R ===
[REDAKTION: Tryckt s. 11; "gene-" + "ralis;" = "generalis;"; kustod "si" borttagen.]
ralis; quia multa sunt sensibus vix pervia, quemadmodum spiritus omnes & modi, quibus mentes adficiuntur, quæ in sensus externos non incurrunt, sed intellectu duntaxat percipiuntur. Ex quibus concludunt certitudinem ac evidentiam sensus non esse criterium veritatis. Igitur aliud exhibent nimirum perceptionem mentis claram atque distinctam, quam ita probant: Potest quidem esse vera, ajunt, cum nulla sit falsitas cognitionis, ubi non datur obscuritas, nec obscuritas, ubi non ignorantia. Certa, nam alia de caussa certus non sum, me existere, etiam-

=== p018_pdf010_L ===
[REDAKTION: Tryckt s. 12; "etiam-" + "si" = "etiamsi"; kustod "men-" borttagen.]
si dubitem vel fallar, quam quia certum est, nunquam fieri posse, ut cognitio clara & distincta sit falsa. Constat enim quod clare & distincte percipitur, eum, qui dubitat aut fallitur, adeoque cogitat, existere. Denique est etiam certitudinis, veritatisque & quarundam aliarum cognitionum argumentum clara & distincta perceptio, quia adhibetur etiam ad probanda ipsa axiomata generalia.

§. V.
AD sententiam Cartesianorum de criterio veritatis constituendo proxime accedit Nob. D. Ehrenfried Valter von Tschirnhausen in Medicina

=== p019_pdf010_R ===
[REDAKTION: Tryckt s. 13; kustod "inve-" borttagen.]
mentis part. II. Sect. I. statuens, distinctum alicujus rei conceptum illud omnino esse. Atque ut tota res eo evaderet illustrior, exemplis eandem probare satagit; quæ a baculo petit, cujus pars avulsa minor certo certius concipitur, quam integer; & a circulo in quo omnes radios certissime concipimus esse æquales. Quidquid enim quis ita concipit, ut veram non tantum ipsemet habeat ejus rei ideam, sed etiam solis verbis alii ejus rei antea prorsus ignaro eam excitare valeat, is tuto confidere potest, se rem illam vere concepisse, atque genuinum veritatis criterium

=== p020_pdf011_L ===
[REDAKTION: Tryckt s. 14; kustod "cipi" borttagen.]
invenisse, eundemq; conceptum satis idoneum esse ad alias veritates inde eliciendum. Nam si primum posset concipi, posset etiam secundum & tertium & deinceps; e contrario si primum non concipiatur, nec secundum, nec tertium. Atque hic processus in concipiendo sine ullo periculo tuto peragi contendit. Proinde affirmare & negare nihil aliud esse, quam voces externas, indicantes nos in mente quidquam posse vel non posse concipere. Atque nullam aliam differentiam dari inter ens & non ens, quam inter possibile & impossibile, seu inter id quod concipi, vel non con-

=== p021_pdf011_R ===
[REDAKTION: Tryckt s. 15; "con-" + "cipi" = "concipi"; kustod "sen-" borttagen.]
cipi potest. Eandem quoque rationem esse axiomatum vulgarium: Ex nihilo nihil fit. Non entis nullæ sunt proprietates. Perindeque esse ac si dicerem, ex eo, quod non concipitur, nequit aliud, quod concipitur, deduci. Hinc omne veritatis criterium in conceptu rerum claro atque distincto consistere concludit. Igitur multus est in eo, ut ostendat genuinum discrimen inter facultatem concipientem & percipientem, seu intellectum, & imaginationem. Prioris ope concipimus ideas objectorum, aliis nudis tantum verbis perfecte communicabiles; per posteriorem autem ope

=== p022_pdf012_L ===
[REDAKTION: Tryckt s. 16; kustod "mi-" borttagen.]
sensuum percipimus externa, sive, grata sint, sive ingrata. Atque sic Regulam Sect. Ult. p. 46. proponit, ad quam quis examinare potest, num rem revera concipiat, an eandem sibi tantum imaginetur. Vide hac de re plura in medicina mentis part. II. Sect. I. pag. 34. & seq. Plures opiniones recensere non videtur necessarium. Nam, qui in extrema abierunt, omnes aut sensui aut rationi nimium tribuerunt.

§. VI.
EXpensis itaque hisce de criterio hoc constituendo variorum sententiis, ad easdem pro modulo ingenii exa-

=== p023_pdf012_R ===
[REDAKTION: Tryckt s. 17; "exa-" + "minandas" = "examinandas"; arksignatur B och kustod "quis" borttagna.]
minandas porro properamus. Quod ad primam attinet, ea tanto minus nobis arridere potest, quanto majorem Epicurei & Peripatetici sensibus nudis addunt fidem; quippe quos, licet in omnibus non decipiant, in multis tamen fallere experientia doceat qvotidiana, quod etiam multis comprobari potest exemplis. Igitur si remota ratione notitia nudis sensibus adquisita adquiescere velimus, admodum certe vacillans esset in multis cognitio humana. Notitia enim, quæ solo sensu duce adquiritur, tantummodo est confusa, & judicium intuitivum in multis errat. Nam licet

=== p024_pdf013_L ===
[REDAKTION: Tryckt s. 18; kustod "ræque," borttagen.]
quis omne adhiberet studium, circumstantiis circa quædam objecta expendendis; oleum tamen & operam perderet, quia vix ac ne vix quidem soli sensui sunt pervestigabiles. Exemplo nobis sint colores, quos clare satis a nobis percipi constat; notionem tamen eorum in physicis multa involvere, quæ nunquam attingit sensus, extra dubium est; licet eos accurate distinguere nobis non sit impossibile. Dantur etenim quædam in illis, adeo minuta, ut exquisitissimo microscopio observari atque detegi non possint. Quem in censum veniunt etiam ceteræ qualitates sensibiles saltem ple-

=== p025_pdf013_R ===
[REDAKTION: Tryckt s. 19; "ple-" + "ræque," = "pleræque,"; kustod "quan-" borttagen.]
ræque, si non omnes. Proinde celeberr. Volf. in Log. part. II. Cap. II. §. 688. Qvod si, inquit, in re clare percepta non nisi talia contineantur, quæ solo sensu distinguere in potestate hominis minime positum; notionem sensu duce non licet consequi nisi confusam. Hisce accedit quoque quod plurima objecta sensui humano aliter objiciantur, quam re ipsa sunt. Sic sol supra horizontem adparet instar disci plani. Qui vero eum hac gaudere figura judicat valde errat. Nam vel ex maculis in sole dudum est observatum, quod sphæricam habeat figuram. Unde constat

=== p026_pdf014_L ===
[REDAKTION: Tryckt s. 20; kustod "vimus" borttagen.]
quanta & qualis fides sensibus solis sit habenda. Quod autem Epicureorum concernit prænotionem, seu notionem anticipatam, cujus ope mens nostra, aliis intenta functionibus, veritatem investigat, & ad quam ceu criterium eandem examinat; cum etiam ea originem debeat sensibus, hinc ejusdem fere certitudinis eandem cum priori esse jure existimamus. Nec Cartesiani nobis placent, qui omnem omnino sensibus derogant fidem. Si enim sensibus omnem detrahamus fidem, certe omnis notitia objectorum, quæ per sensus est haurienda, fallit, quod quidem absurdum. Nam no-

=== p027_pdf014_R ===
[REDAKTION: Tryckt s. 21; "no-" + "vimus" = "novimus"; kustod "ubi" borttagen.]
vimus experientiam sensualem tantæ esse interdum necessitatis, ut sine hac in multis veritas investigari non possit. Licet cognitio quorundam objectorum ita se habeat, ut omnino sensibus non pateat, quemadmodum ex antecedentibus constat; non tamen inde sequitur, quod circa verum inquirendum illorum nullus prorsus sit usus. Tschirnhausii doctrina imperfectionis merito arguitur, quia nullam conceptibilitatis & inconceptibilitatis definitionem dedit, sed in exemplis duntaxat adquievit. Et, quod veritatem tum nobis optime perspectam ex mente Tschirnhausii habeamus,

=== p028_pdf015_L ===
[REDAKTION: Tryckt s. 22; kustod "per-" borttagen.]
ubi cogitationes nostras cum aliis ita communicare possumus, gratis asseritur: quia dantur ideæ deceptrices cum aliis juxta communicabiles, ut alter perinde ac nos sibi videatur veram rei ideam habere, cum tamen falsissima sit. Et docet experientia omnium temporum tantum non infinitos errores cum aliis communicatos fuisse.

§. VII.
REstat jam, ut nostram de criterio veritatis sententiam dicamus. Quod attinet veritates abstractas e. g. Ontologicas & Mathematicas ideo illas admittimus, quia ratio non potest non easdem

=== p029_pdf015_R ===
[REDAKTION: Tryckt s. 23; kustod "vatio-" borttagen.]
perspicere. Unde novimus, quod impossibile sit idem esse & non esse, nisi quia hoc clare atque distincte percipimus, ejusque contrarium imperceptibile est? Unde constat bis duo esse quatvor, & triangulum habere tres angulos, nisi quia sic & non aliter concipimus? Idem de conclusionibus ex primis veritatibus per longam ratiociniorum seriem deductis valet; siquidem a veritate principiorum suam certitudinem mutuantur, & in singulis conclusionibus eadem evidentia animadvertitur. Quod vero spectat cognitionem existentium, illa certitudinem suam confirmatura ad obser-

=== p030_pdf016_L ===
[REDAKTION: Tryckt s. 24; "obser-" + "vationem" = "observationem"; kustod "va-" borttagen.]
vationem & experientiam provocat. Immo impossibile est, quæ re vera existunt, sine fundamento experientiæ cognoscere. Patet hoc ex inductione; neque pro parte contraria ullum exemplum monstrabitur. Quod Astronomi observationibus, & Physici experimentis sua stabiliant, norunt omnes. De scientia medica idem constat. Neque negotia humana aliter quam per experientiam explorantur. Scientiam Politicam ab experientia natam esse, ejusque praxin experientiam præsupponere, adeo etiam est perspectum, ut probatione non egeat. Plura congerere super-

=== p031_pdf016_R ===
[REDAKTION: Tryckt s. 25; "super-" + "vacaneum" = "supervacaneum"; arksignatur C och kustod "in-" borttagna.]
vacaneum ducimus. Ubi autem observationum & experientiæ mentionem facimus, non excludimus rationem. Hæ [OSÄKER: H-VII-01; trycket har "Hæ", avser grammatiskt "Hæc" syftande på ratio] enim observata examinare & experientiam regere debet. Sic Astronomi & Physici suas partes explere nequeunt, nisi Mathesios puræ scientia sint instructi. Neque ex historiæ lectione & variorum in vita humana casuum observatione ad prudentiam proficit, nisi qui judicio practico gaudet, rerumque caussas rimari valet. Addimus experientiam haud raro confirmare, quod ratio a priori invenit. Sic calculum astronomicum phænomena confirmant. Sic veritatem

=== p032_pdf017_L ===
[REDAKTION: Tryckt s. 26; kustod "ra-" borttagen.]
inventi mechanici opus ipsum confectum probat. Ex hisce itaque sequitur, rationem & experientiam esse fontes omnis veritatis. Unde autem veritas ac certitudo primum enascitur, hinc etiam omnis quæstio de vero & falso, certo & incerto, dijudicanda venit. Ergo etiam ratio & experientia sunt criteria veritatis. Sed dicat aliquis: unde mihi constabit de certitudine rationis & experientiæ? Ejusmodi criterium qværo, unde convincar firma esse rationis & experientiæ dictata. Diximus jam modo experientiam subjectam esse debere rationi; & sensuum errores a

=== p033_pdf017_R ===
[REDAKTION: Tryckt s. 27; slutsida för latinsk brödtext.]
ratione corrigendos esse, omnes largiuntur, quod & fieri posse ipsa experientia docet. Verum si statuimus in nobis aliud principium ratione superius, a quo ipsa ratio examinabitur, quale hoc erit? Rationale ne an irrationale? Utique rationale, adeoque res eodem recideret, & ratio nihilominus supremus veritatis judex maneret. Atque omnes regulæ, ad quas in ratiocinando respicimus, nullius forent pretii, nisi ratio earum veritatem primum adgnosceret. Fatemur argumentum hoc præstantissimum copiosius pertractari potuisse, imo forte debuisse; sed temporis & facultatum rationem habentes imponimus finem.

=== p034_pdf018_S ===
[REDAKTION: Onumrerad s. [28], svensk gratulationsdikt på fraktur.]
Til Herr Respondenten.

I sanning, som wårt inre lius
Otwungit älskar i sitt huus,
Ha’n I min Bror hälst welat söka,
At wisa Edert mogna wett,
När wittra ämnet medel sedt
Naturligen dess grund föröka.
En ogemener konst wist är,
Se sant och osant, at man lär
Med wett dem bägge så uhrskilja,
At sanning uti gyldne pracht
Går fram och dödar lögnens macht,
När andra oss bedraga wilja
I ha’n min Bror med digert wett
Behiertat, at förfarenhet
Ett sundt förnuft anledning gifwer,
Rätt sluta om alt hwad som rörs,
Gie redigt swar på det som hörs,
Så sanning i sin prydnat blifwer.
Ty hoppas jag Ehr flijt blir lönt,
Ehr nijt med ächta Lager krönt
Af allom, som dess pracht wärdera.
Dernäst jag ber: sielf hennes Far
Tildele Eder åhr och dar,
Och hwad Ehr wälgång kan förmera.

Önskas af
PET. RINGH.
Wexionensi.
```
