# Hartman 1804 – Fria Klassiker Pilot 002

Version 0.1, arbetsöversättning. Originalverket består av fyra disputationsdelar med sammanhängande paginering 1–51, inte fyra självständiga avhandlingar. Hartman står som författare och Lundgren, Westzynthius, Edman respektive Appelgren som respondenter. I den här utgåvan sammanfogas huvudtexten och § 2 delas redaktionellt efter Hartmans egna sex operationer. Tillagda rubriker och argumentanalyser är inte del av originalet.

## Lager
- `sources/`: fyra oförändrade källfiler, SHA-256 i metadata. Inget faksimil tillhandahållet.
- `latin_diplomatic.txt`: ordagrann utvinning av befintliga transkriptioner, med tydliga filgränser. Inte en självständig diplomatisk transkription av trycket.
- `latin_normalized.txt`: försiktig normalisering i passagernas läsordning. Transkriptionens tydliga ortografiska rättelser används selektivt; osäkra läsningar bevaras. `latin_normalized_index.json` och `review_log.json` gör normaliseringen spårbar. Rättelselistan återges utan automatisk rättning.
- `svenska_textnara.md`: fullständig svensk grundöversättning av avhandlingens huvudtext, titelblad, dedikation, författarnoter, citat och rättelser, med passage-ID och källstycken.
- `svenska_lasutgava.md`: samma översättning utan redaktionell apparat; inte en andra oberoende översättning.
- `svenska_kommenterad.md` och `Hartman_1804_kommenterad_oversattning_v0.1.docx`: översättning, noter, översättningskommentarer, kritiska argumentrekonstruktioner och en kort jämförelse med 1801 års avhandling.
- `passage_alignment.json`: 111 passager med svenska och exakt källtext. Källindex är nollbaserade per DOCX inklusive tomma stycken; en passage kan omfatta två filer. Sidnummer avser tryckets markörer, inte Word-sidor.
- `terminology.json`: 70 preliminära terminologiposter; `alternative_readings.json`: 41 öppna läs- och tolkningsfrågor; `philosophical_arguments.json`: 43 källanknutna rekonstruktioner.
- `redaktionellt_tillagg_original.txt` och `redaktionellt_tillagg_svenska.md`: senare sammanfattningar i fjärde filen, separerade från Hartmans text.
- `metadata.json`, `review_log.json`: proveniens, normaliseringar, strukturell fullständighetskontroll och Q-status.

## Kvalitet och publicering
Samtliga 269 icke-tomma, relevanta källstycken för avhandlingens text och förtexter (utom sidmarkörer och etiketter för tomma sidor) har en passagekoppling exakt en gång. Detta är en strukturell kontroll; den bevisar inte ord-för-ord-riktighet. Q0 på både transkription och översättning. Varken faksimil, citerade utgåvor eller officiella historiska ämbetstitlar har verifierats oberoende. Citerade tyska, engelska och franska texter har översatts som de återges i avhandlingen. Latinska och grekiska exempelord kan stå kvar där de är ämnet för en diskussion. Starkt tidsbundna uttryck och påståenden har bevarats, med redaktionell kommentar vid behov.

Före publicering: hämta faksimil och verifiera bibliografiska uppgifter, källtranskriptionens och tilläggens användningsvillkor; kollationera och kontrollera särskilt §§ 2.II, 4, 5 och 7 inklusive citaten; låt en latinist och en filosofihistoriker oberoende granska översättningen. Uppgradera Q-nivå endast för faktiskt granskade passager. Bevara tidigare versioner.
