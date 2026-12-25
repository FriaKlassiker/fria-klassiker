# Fria Klassiker: kvalitetsgranskning av källunderlag och Dual-OCR

## Hassel / Bergstedt, *De criterio veritatis* (1736)

**Version:** 0.1 · **Datum:** 21 december 2026  
**Bedömt material:** de 34 delade faksimilsidorna (`pages_split/`), Dual-OCR-körningarna (`ppocrv6` och `catmus`), oenighetsrapporten (`disagreement_report.json` / `.md`) samt `ppocrv6_normalized.txt` och `ppocrv6_diplomatic.txt`.  
**Status:** bildkontrollerad källgranskning och preliminär arbetsbas inför översättning med Gemma 27B. Ingen slutgranskad kritisk utgåva eller oberoende mänsklig dubbelkollation.

## 1. Samlad bedömning

**De råa Dual-OCR-filerna kan inte användas direkt som översättningsunderlag utan bildkontroll, men efter fullständig faksimilkontroll av samtliga 34 sidor håller källtexten hög kvalitet som preliminär arbetsbas för översättning med Gemma.**

Bildmaterialet för *De criterio veritatis* (Åbo 1736) är ovanligt rent och läsbart i den latinska brödtexten (`p007`–`p033`), vilket gör att PP-OCRv6 och CATMuS i stora delar ligger nära varandra. Ändå innehåller råfilerna **systematiska och filosofiskt avgörande fel** som skulle förvanska både verkets identitet och dess centrala argument om de fördes vidare okorrigerade:

1. **Huvudtiteln försvinner i båda OCR-körningarna:** på titelbladet (`p001_pdf001_S`) missar både PP-OCRv6 (`N` / `PID,`) och CATMuS (`a2 f` / `1d5`) de stora versalraderna `CRITERIO VERITATIS,`.
2. **Stora anfanger tappas systematiskt**, vilket i ett fall vänder en central tes till sin motsats: på s. 3 (`p009_pdf005_R`, § II) blir `NOn audiendi sunt` till `On audiendi sunt` i PP-OCRv6 (negationen faller bort). Samma anfangsbortfall drabbar `Longe` (`p002`), `DE` (`p007`), `PRæsupposito` (`p011`), `AT` (`p015`), `AD` (`p018`), `EXpensis` (`p022`) och `REstat` (`p028`).
3. **Gemensamma OCR-fel i bärande filosofiska begrepp** trots enighet eller liten teckenskillnad:
   - På s. 2 (`p008_pdf005_L`, § I) läser PP-OCRv6 `judicis` och CATMuS `judicu` i avhandlingens grunddefinition av sanning (`Veritas est consensus judicii nostri cum re repræsentata`). Båda missar `judicii` ("vårt omdöme"), vilket annars förvandlar sanning till "vår domares överensstämmelse".
   - På s. 21 (`p027_pdf014_R`, § VI) läser **båda** OCR-motorerna samstämmigt `pareat` ("lyder"), medan en beskuren högupplöst kontroll av faksimilet tydligt visar `pateat` (`ut omnino sensibus non pateat`, "att den alls inte står öppen för sinnena").
   - På s. 17 (`p023_pdf012_R`, § VI) förvanskas facktermen `confusa` (*notitia confusa*) till `contusa` (PP-OCRv6) respektive `conmla` (CATMuS).
4. **Svensk fraktur faller samman i CATMuS och skadas i PP-OCRv6:** de fyra svenska paratextsidorna (`p004`–`p006` och `p034`) står för merparten av hela verkets oenighet (19,7–23,0 % teckenskillnad och 68–73 % ordskillnad mellan modellerna).

Samtliga dessa fel har nu lösts direkt mot faksimilbilderna. Kvar står endast **fyra öppna trycktekniska/källkritiska markeringar** (`H-DED-01`, `H-III-01`, `H-III-02`, `H-VII-01`) där själva 1736 års tryck har egenheter som inte bör rättas tyst.

## 2. Vad som har kontrollerats

Samtliga filer i det bifogade paketet har granskats:

- `catalog_meta.json`: kataloguppgifter, skanningsomfattning och källänkar.
- `pages_split/*.jpg`: **samtliga 34 delade sidbilder (`p001_pdf001_S`–`p034_pdf018_S`) har inspekterats visuellt**, med kompletterande högupplösta beskärningar för svåra ställen (`p004`, `p027`, `p031`, `p034`).
- `02_transcript/dual_ocr/ppocrv6/*.txt` och `catmus/*.txt`: fullständig programmatisk ord- och teckenjämförelse sida för sida.
- `02_transcript/disagreement_report.json` och `.md`, samt `ppocrv6_normalized.txt` och `ppocrv6_diplomatic.txt`.

**Kontrollens gräns:** alla 34 sidor har fått visuell kontroll mot faksimil, med särskild djupläsning av titelblad, svenska frakturverser, paragrafinledningar, sidskarvar och varje ord där PP-OCRv6 och CATMuS avviker eller där latinets syntax/filosofi väcker misstanke. Arbetsbasen är ändå en preliminär AI-granskad lästext och ersätter inte en oberoende mänsklig kollation mot originalexemplaret.

### Bildstruktur och datering

| Sid-ID | Tryckt sida | Innehåll |
|---|---|---|
| `p001_pdf001_S` | Onumrerad | Titelblad. Handskrivna arkivpåskrifter överst (`No 26`, `26`, `N:o 11.`). |
| `p002_pdf002_L`–`p003_pdf002_R` | Onumrerade | Latinsk dedikation till Växjöbiskopen Gustaf Adolf Humble (tryckt `HUMBRE`), undertecknad `Joh. Bergstedt`. |
| `p004_pdf003_L`–`p005_pdf003_R` | Onumrerade | Svensk versdedikation på fraktur till Carl Edvard Fock och Maximilian Carplan, undertecknad `JOHAN M. BERGSTEDT`. |
| `p006_pdf004_L` | Onumrerad | Svensk versdedikation på fraktur till handelsmannen Carl Mag. Siercken i Åbo, undertecknad `IOHAN: M: BERGSTEDT`. |
| `p007_pdf004_R` | [1] (onumrerad) | Dekorativ vinjett, `§. I.` (början). Arksignatur `A`, kustod `hibe-`. |
| `p008_pdf005_L`–`p009_pdf005_R` | 2–3 | Fortsättning av `§. I.` och början av `§. II.` (s. 3). Arksignatur `A2`. |
| `p010_pdf006_L` | 4 | Fortsättning av `§. II.` |
| `p011_pdf006_R`–`p015_pdf008_R` | 5–9 | `§. III.` (epikuréernas och peripatetikernas kriterier) och början av `§. IV.` (s. 9). |
| `p016_pdf009_L`–`p018_pdf010_L` | 10–12 | Fortsättning av `§. IV.` (kartesianerna) och början av `§. V.` (s. 12). Skanningssegment 1 och 2 fogas sömlöst vid s. 11–12 (`etiam-` / `si dubitem vel fallar`). |
| `p019_pdf010_R`–`p022_pdf012_L` | 13–16 | Fortsättning av `§. V.` (Tschirnhausen, *Medicina mentis*) och början av `§. VI.` (s. 16). |
| `p023_pdf012_R`–`p028_pdf015_L` | 17–22 | Fortsättning av `§. VI.` (kritisk prövning av epikuréer, kartesianer och Tschirnhausen; Wolff-citat s. 19) och början av `§. VII.` (s. 22). Arksignatur `B` (s. 17). |
| `p029_pdf015_R`–`p033_pdf017_R` | 23–27 | Fortsättning och avslutning av `§. VII.` (förnuft och erfarenhet som sanningskriterier; `imponimus finem`). Arksignatur `C` (s. 25). |
| `p034_pdf018_S` | [28] (onumrerad) | Svensk gratulationsdikt på fraktur (`Til Herr Respondenten.`), undertecknad `PET. RINGH. Wexionensi.` |

**Verifiering av titelblad och katalogmetadata:** Titelbladet (`p001_pdf001_S`) bekräftar exakt uppgifterna i `catalog_meta.json`: preses är **Henrik Hassel** (*Eloquentiæ profess. Reg. & Ord.*), respondent är **Johan Bergstedt** (*Vex. Smolandus*), lärosäte är **Kungliga akademien i Åbo** (*Ampl. Collegii Philosoph. Aboensis*), disputationsdatum är **18 juni 1736** (*ad d. XVIII. Junii Anno MDCCXXXVI*) och tryckare är **Johan Kiämpe** (*R. Ac. Typ.*). Inga blanka sidor finns i paketet. Originalet saknar tryckta fotnoter; litteraturhänvisningar står inne i löptexten.

## 3. Bedömning av varje steg

| Steg | Bedömning | Underlag och betydelse |
|---|---|---|
| Bildunderlag (`pages_split/`) | Mycket gott | Alla 34 sidor är skarpa, väl beskurna och läsbara. Enstaka slitna typer (t.ex. `Hæ` för `Hæc` på s. 25) och tät fraktur kräver inzoomning men ger säkra avläsningar. |
| PP-OCRv6 | Bra på latinsk antikva, svag på titelblad, anfanger och fraktur | Bevarar 150 långt `ſ`, men missar helt huvudtiteln (`CRITERIO VERITATIS`), tappar anfanger (inkl. `N` i `Non audiendi`), blandar ihop kustoder/arksignaturer med brödtext (`adhibeA`) och gör f/ſ- samt c/e-fel (`judicis`, `ingenui`, `contusa`, `fine`). |
| CATMuS | Bra komplement på latinsk brödtext, oanvändbar på svensk fraktur | Normaliserar bort långt `ſ` (0 st) och räddar flera PP-OCR-fel (`ingenii`, `sine periculo`, `part. II.`, `eodem`), men faller helt ihop på fraktur (`p004`–`p006`, `p034`, 68–73 % ordskillnad) och delar vissa fel med PP-OCRv6 (`judicu`, `pareat`, saknad titel). |
| Oenighetsmönster (Dual-OCR) | Hög diagnostisk nytta, men otillräcklig ensam | Total normaliserad oenighet är 5,18 % tecken / 23,79 % ord (288 listade ord-oenigheter), kraftigt driven av de 4 fraktursidorna. 18 av 34 sidor ligger ≥ 2,5 % teckenskillnad. Fallet `pareat` → `pateat` (s. 21) bevisar att **enighet mellan två OCR-motorer inte är bevis på korrekthet**. |
| Läsordning, sidskarvar och noter | Enkel och obruten | Enspaltig trycksats utan fotnoter. Samtliga sidskarvar (inkl. övergången mellan skanningssegment 1 och 2 vid `p017`–`p018`, `etiam-`/`si`) är verifierade. Enda tryckskada i sidskarv är `extenu-` [kustod `ave-`] / `verit` på s. 8–9 (`H-III-01`). |

## 4. Dokumenterade läsbeslut med bildbelägg

Totalt har **41 flaggade eller bildidentifierade läsbeslut** fastställts mot faksimilbilderna (samtliga lagrade i `04_Hassel_1736_De_criterio_veritatis_lasbeslut_v0.1.json`). Nedan redovisas de centrala fallen där OCR-felen direkt hade förändrat verkets titel, filosofi eller logik.

### 4.1 Urval av kritiska läsbeslut

| Sid-ID (tryckt s.) | PP-OCRv6 | CATMuS | Fastställd bildläsning | Betydelse för innebörden |
|---|---|---|---|---|
| `p001_pdf001_S` (titel) | `N` / `PID,` | `a2 f` / `1d5` | `CRITERIO VERITATIS,` | Båda motorerna tappar avhandlingens huvudtitel. |
| `p008_pdf005_L` (s. 2, § I) | `judicis` | `judicu` | `judicii` | **Ändrar sanningsdefinitionen:** sanning är *vårt omdömes* (`judicii`) överensstämmelse med saken, inte *vår domares* (`judicis`). |
| `p009_pdf005_R` (s. 3, § II) | `On audiendi` | `Non audiendi` | `NOn audiendi` | **Ändrar negation:** utan anfangen `N` försvinner förkastandet av skeptikerna. |
| `p009_pdf005_R` (s. 3, § II) | `ingenui` | `ingenii` | `ingenii` | Skeptikerna framför paradoxer för att visa *skarpsinne* (`ingenii`), inte *frisinnighet* (`ingenui`). |
| `p012_pdf007_L` (s. 6, § III) | `fine periculo` | `sine periculo` | `sine periculo` | Epikuréerna vädjade *utan fara* (`sine`) till sinnenas visshet. |
| `p015_pdf008_R` (s. 9, § IV) | `I his` | `T his` | `AT his` | Återställer den adversativa övergången till kartesianernas motsatta ståndpunkt. |
| `p019_pdf010_R` (s. 13, § V) | `part. H.` | `part. II.` | `part. II.` | Rätt verkhänvisning till Tschirnhausens *Medicina mentis*, del II. |
| `p023_pdf012_R` (s. 17, § VI) | `contusa` | `conmla` | `confusa` | **Fackterm:** kunskap vunnen enbart genom sinnena är *oklar/grumlig* (`notitia confusa`), inte "sönderstött" (`contusa`). |
| `p027_pdf014_R` (s. 21, § VI) | `pareat` | `pareat` | `pateat` | **Gemensamt OCR-fel:** vissa objekts kunskap *står inte öppen för sinnena* (`sensibus non pateat`), snarare än "lyder sinnena" (`pareat`). |
| `p029_pdf015_R` (s. 23, § VII) | `exitentium` / `peripicere` | `exinnuum` / `perspicere` | `existentium` / `perspicere` | Återställer avhandlingens skiljelinje mellan abstrakta sanningar och *kunskapen om det existerande* (`cognitio existentium`). |
| `p032_pdf017_L` (s. 26, § VII) | `iraque` / `jusmodi` | `itaque` / `E jusmodi` | `itaque` / `Ejusmodi` | Återställer slutledningsmarkören och inledningen till den avslutande regressinvändningen. |
| `p004`–`p006`, `p034` | `Är`, `kandets`, `eit`, `flift`, `nist` | kraftigt förvrängd | `När`, `landets`, `eij`, `flijt`, `nijt` | Återställer läsbar och trogen 1700-talssvenska i dedikationerna och gratulationsdikten. |

### 4.2 Två konkreta exempel på hur dolda fel ändrar filosofin

**1. Sanningsdefinitionen i § I (`p008_pdf005_L`, s. 2):**  
Originalet definierar logisk sanning kursivt: *Veritas est consensus judicii nostri cum re repræsentata* ("Sanning är vårt omdömes överensstämmelse med den föreställda saken"). Eftersom PP-OCRv6 läste `judicis` och CATMuS `judicu` riskerar en oövervakad översättning att införa en "domare" redan i grunddefinitionen, vilket bryter kopplingen till fortsättningen (`an judicium nostrum sit verum vel falsum`, `judicia nostra`).

**2. Sinneserfarenhetens räckvidd i § VI (`p027_pdf014_R`, s. 21):**  
I kritiken av kartesianerna medger Hassel/Bergstedt: *Licet cognitio quorundam objectorum ita se habeat, ut omnino sensibus non pateat … non tamen inde sequitur, quod circa verum inquirendum illorum nullus prorsus sit usus.* Både PP-OCRv6 och CATMuS läste `pareat`, vilket hade gett en missvisande lydnadsmetafor ("inte lyder sinnena") i stället för kunskapsteoretisk tillgänglighet ("alls inte står öppen för sinnena"). Exemplet illustrerar varför riktad beskärning och bildkontroll krävs även när båda OCR-motorerna är överens.

## 5. Kvarvarande `[OSÄKER]`-frågor och rekommendation inför Gemma-översättning

Inga passager i verket är oläsliga (`[OLÄST]` = 0). Däremot kvarstår **fyra dokumenterade trycktekniska/källkritiska frågor** (`[OSÄKER]`) i 1736 års tryck:

1. **`H-DED-01` (`p002_pdf002_L`):** Trycket stavar Växjöbiskopen Gustaf Adolf Humbles namn `HUMBRE,`. Formen bevaras i arbetsbasen och förklaras i kommentarsnivån.
2. **`H-III-01` (`p014_pdf008_L`–`p015_pdf008_R`):** Sidan 8 slutar `extenu-` med kustoden `ave-`, men s. 9 inleds `verit` (bortfallet `a` för `extenuaverit`). Översätt utifrån `extenuaverit` och notera sättarfelet i kommentaren.
3. **`H-III-02` (`p015_pdf008_R`, s. 9):** Trycket skriver `ut hominis & bovis, adeoque inde fit Centaurus` (människa och oxe → kentaur). Översätt troget ("människa och oxe") och kommentera sakavvikelsen separat utan tyst ändring till "häst".
4. **`H-VII-01` (`p031_pdf016_R`, s. 25):** Trycket saknar slut-c i `Hæ enim observata examinare & experientiam regere debet` (avser grammatiskt `Hæc`, syftande på `ratio`). Översätt syftande på förnuftet och dokumentera tryckfelet i kommentaren.

**Rekommendation:** Arbetsbasen (`04_Hassel_1736_De_criterio_veritatis_arbetsbas_v0.1.txt`) och Gemma-underlaget (`04_Hassel_1736_De_criterio_veritatis_Gemma_underlag_v0.1.md`) är redo för en första fullständig svensk arbetsöversättning i Gemma 27B i Fria Klassikers tre textnivåer. De fyra svenska paratextsidorna på 1700-talsvers (`p004`–`p006`, `p034`) bör bevaras som svenska originaltexter (eventuellt med varsam moderniserad läshjälp i kommentarsdelen, inte "översättas" som om de vore latin). Före publicering på Fria Klassiker rekommenderas en kort mänsklig stickprovskollation av de fyra `[OSÄKER]`-ställena samt en argumentkontroll av negationerna i §§ II, IV, VI och VII.
