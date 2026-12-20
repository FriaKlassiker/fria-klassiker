# Fria Klassiker: process med öppna modeller och gemensam slutgranskning

Arbetsunderlag v0.1, 20 december 2026. Baserat på piloterna Hasselbom/Lundmarck 1732 och Miltopaeus/Platinus 1665.

## Utgångspunkt

Vi har nu två fullständiga svenska arbetsöversättningar med källkopplingar, kommentarer, termregister och argumentanalyser. Hasselbom omfattar tio numrerade avsnitt och Miltopaeus fyrtio. Båda har granskats med AI-stöd. Davids slutgranskning återstår. De är därför användbara som utvecklingsmaterial och som underlag för ett kommande referensurval, men ännu inte ett fastställt facit för att mäta översättningskvalitet.

Min rekommendation är att låta öppna modeller göra den återkommande första bearbetningen och använda vår tid till textens svåra betydelseskillnader, källproblem och slutliga redaktionella beslut. Vi bör välja modeller efter hur mycket korrekturläsning de sparar vid en bestämd kvalitetsnivå. Hastighet och lågt pris per genererad token är sekundära om utkasten kräver omfattande reparation.

Detta dokument är ett förslag till nästa försök. Inga öppna modeller har körts eller jämförts i denna pilot, och inga uppskattade besparingar redovisas som uppmätta resultat.

## Vad de två texterna faktiskt lärde oss

| Fall | Vad som måste bevaras | Följd för processen |
|---|---|---|
| Hasselbom, §§ I–V: cognitio historica | Faktakännedom, även om egna erfarenheter; ordet avser här inte historieämnet. | Termer behöver betydelsebeskrivning och källbelägg. |
| Hasselbom, § VIII: bestämd kvantitet | Påståendet att något har en kvantitet skiljs från vår möjlighet att ange den. | Också sammanfattningar och argumentanalyser måste granskas för förstärkta slutsatser. |
| Hasselbom, § X: den som kan bevisa | Slutsatsens villkor måste finnas kvar. | Granska negationer, kvantifikatorer, villkor och modalord särskilt. |
| Hasselbom, § VIII: ignota ab ignotis | Tryckets ovanliga ordalydelse och möjligheten till tryckfel ska båda synas. | Modellen får föreslå rättelser i ett separat fält. |
| Hasselbom, § III, och Miltopaeus, §§ XV–XVIII: pneumatica | Luftpumpen i antlia pneumatica respektive läran om andliga väsen. | En termbank över flera verk måste lagra sammanhang och betydelser, inte bara globala ordpar. |
| Miltopaeus, §§ XXVII–XXVIII: formellt och objektivt begrepp | Föreställningsformen i själen skiljs från saken såsom föremål. | Allmänna läroboksförklaringar behöver kontrolleras mot just denna text. |
| Miltopaeus, § XXXVI: species | Föreställningsform i ett led och art i ett annat. | Även inom samma stycke kan ett ord kräva olika svenska återgivningar. |
| Miltopaeus, §§ XX–XXI och XXXIV–XXXV | Citerad ståndpunkt, invändning och svar har olika avsändare. | Segmentera efter argumentets struktur och behåll tillräckligt omgivande text. |
| Miltopaeus, Wexionius lyckönskning: Lamina/lumina | Svenskans ⟦ljus?⟧ är ett redovisat förslag, inte säker avläsning. | Läsosäkerhet ska följa med genom hela kedjan till slututgåvan. |

Belägg och utförligare kommentarer finns under dessa passage-ID:n i respektive pilots `passage_alignment.json`, `translation_commentary.json` och `svenska_kommenterad.md`.

## Föreslagen arbetskedja

| Steg | Automatiserbart arbete | Vår granskning |
|---|---|---|
| 1. Källregistrering | Spara originalfil, sidordning, bibliografiska uppgifter och identifierare. | Bekräfta vilket verk, exemplar och textomfång som behandlas. |
| 2. Transkription | OCR eller bildmodell ger radtrogen text och markerade läsfrågor. | Kontrollera svåra tecken, namn, marginaler och sidövergångar mot bilden. |
| 3. Textstruktur | Sammanför avstavningar, identifiera rubriker och koppla varje passage till källblock. | Bekräfta argumentgränser och att förtexter, noter och sluttexter ingår. |
| 4. Första översättning | En öppen modell får avsnittet, dess omgivning, verkets disposition och lokal termlista. | Ingen manuell putsning av varje mening i detta steg. Registrera ställen som behöver beslut. |
| 5. Sakgranskning | En separat genomläsning jämför latin och svenska och föreslår konkreta rättelser med belägg. | Jag granskar förslagen mot källan och redovisar alternativ och kvarstående osäkerhet. |
| 6. Slutlig läsning | Samla frågor och förändringar i en granskningsvy. | Du och jag fastställer termval, tolkningar och hur osäkerheter ska presenteras. David står för det mänskliga godkännandet. |
| 7. Utgåvor | Generera läsutgåva, kommenterad version, Word/PDF och webbunderlag ur samma godkända grundtext. | Kontrollera att framställningen och sidlayouten fungerar. |

En fullständig läsning ska ingå i den första piloten. Granskningen bör inte enbart begränsas till ställen som modellen själv flaggar. En modell kan vara säker på en felaktig tolkning, och flera modeller kan dela samma misstag.

För effektivitet kan oförändrade källblock och redan godkända passager behållas mellan versioner. När ett centralt termval ändras ska dess belagda förekomster däremot tas upp igen. Argumentanalys och läshjälp ska genereras efter att grundöversättningen stabiliserats, så att de inte styr om källtextens innehåll.

## Vad modellen ska lämna

Varje passage bör ha separata fält för källtext, svensk översättning, termval, osäkerheter, rättelseförslag och källhänvisning. Kommentarer och rekonstruerade argument får egna fält. En föreslagen latinsk rättelse ska bära både originalets läsning och förslaget.

De befintliga JSON-filerna i piloterna ger en konkret start. Ett kommande körregister behöver också modellnamn, exakt modellversion, promptversion, inställningar, körningstid, granskningsbeslut och vem som fattat beslutet. Att ett svar följer ett schema visar att det går att bearbeta, inte att översättningen är riktig.

Som tekniskt exempel stöder vLLM strukturerad generering med JSON Schema. Det kan användas på en kompatibel server för att få fasta fält i modellens svar. Verktyget och den valda modellen behöver ändå provas tillsammans på vårt schema. Detta är inte en testad installation för projektet. Källa: [vLLM, Structured Outputs](https://docs.vllm.ai/en/stable/features/structured_outputs/).

## Ett litet jämförande försök

Börja med ett urval på omkring 20 sammanhängande passager ur de två verken. Låt urvalet omfatta definitioner, långa perioder, invändning och svar, kontextberoende termer, osäkra tryckformer och paratexter. Storleken är ett praktiskt pilotförslag, inte en beräkning av statistisk styrka.

Vi granskar först urvalet och fryser en referensversion, inklusive de ställen där flera läsningar fortfarande är försvarbara. En del får användas för att utveckla prompten; den återstående delen hålls undan tills upplägget är bestämt. En senare kontroll på ett nytt verk behövs innan slutsatser dras om hela samlingen. Material som används för eventuell finjustering ska inte samtidigt användas som oberoende testmaterial.

Jämför två eller tre modellkandidater under samma villkor. För varje kandidat kan vi jämföra en ensam översättningsomgång med samma utkast efter en separat granskningsomgång. Visa alternativen sida vid sida utan modellnamn när vi bedömer dem. Vid svåra ställen kan en andra granskare först formulera sin egen läsning av latinet innan den ser det första utkastet.

Registrera följande:

- Sakfel: ändrad betydelse, felaktig attribution, bortfall och tillägg utan källstöd.
- Bevarade distinktioner: negationer, villkor, modalitet, kvantifikatorer och centrala termer.
- Osäkerhetshantering: om en verklig läsfråga bevaras eller obemärkt blir ett säkert påstående.
- Granskningsarbete: aktiva minuter per 1 000 ord i den latinska källtexten, antal nödvändiga ingrepp och antal kvarstående öppna frågor.
- Resurser: körtid och kostnad på den maskin som faktiskt används.

Skilj kritiska fel, som en omvänd negation eller en invändning tillskriven författaren, från större men lokala betydelsefel och mindre språkproblem. En uttryckligt markerad försvarbar osäkerhet ska inte räknas som samma sak som ett fel. Modellens egen säkerhet kan sparas som information men bör inte användas som kvalitetsmått utan separat kontroll.

## Forskningsstöd för granskningsupplägget

Freitag med flera (2021) undersökte detaljerad felanalys enligt MQM med professionella översättare och tillgång till dokumentkontext. Studien visar att sättet att granska kan påverka rangordningen av systemen. För oss motiverar det att registrera konkreta fel och låta granskaren se resonemangets sammanhang. Studien fastställer inte kvaliteten på våra historiska latinöversättningar. [Artikel](https://aclanthology.org/2021.tacl-1.87/).

Song med flera (2025) jämförde vanlig MQM-granskning med granskning av två översättningar sida vid sida. I deras kinesiska–engelska och engelska–tyska material gav jämförande upplägg bättre överensstämmelse mellan granskare och synliggjorde subtila fel. Det ger stöd för att pröva samma arbetsform här; förbättringens storlek kan inte överföras till latin–svenska. [Artikel](https://aclanthology.org/2025.acl-long.1002/).

Riley med flera (2026) undersökte ett andra steg där granskaren får redigera tidigare felmarkeringar. Författarna rapporterar högre kvalitet i annoteringarna, främst genom att tidigare missade fel upptäcks. Det är relevant för en arbetsfördelning där modeller gör första markeringar och vi därefter prövar dem. Det ersätter inte kontrollen mot källtexten. [Artikel](https://aclanthology.org/2026.acl-long.1553/).

## Beslut att ta efter försöket

Välj den modell och granskningskombination som ger minst nödvändigt efterarbete vid den kvalitet vi beslutat acceptera. Kontrollera samtidigt licensvillkoren för kod och vikter så att de passar hur Fria Klassiker ska drivas. Först därefter är det meningsfullt att uppskatta texter per vecka, maskinbehov eller nyttan av finjustering.

Den viktigaste fråga att börja med är: **Vilka typer av fel måste vi själva upptäcka i varje text, och vilka typer kan en separat modellgranskning fånga tillräckligt tillförlitligt för att spara vår tid?** De två färdiga piloterna ger nu konkreta fall för att undersöka detta.
