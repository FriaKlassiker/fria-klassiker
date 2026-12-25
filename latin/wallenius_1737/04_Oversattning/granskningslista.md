# Filosofisk avhandling om definitioner — Gransknings- och täckningslista

> **Verk:** Wallenius 1737 — *Filosofisk avhandling om definitioner*  
> **Underlagsversion:** `Fria_Klassiker_Fyra_Oversattningsunderlag_v0.1`  
> **Faktisk modell:** `gemma3:27b` (Ollama digest `6be2e2ba6843`)  
> **Inställningar:** `temperature=0.1`, `num_ctx=32768`, `num_predict=8192`  
> **Kördatum (UTC):** `2026-12-21T11:40:12.411920+00:00`  
> **Status:** Första maskinöversättningsutkast för mänsklig granskning (ej publiceringsgodkänt).

---

## 1. Översatta block och källtäckning

| Block | Avsnitt | Sid-ID | Källord | Körtid | Källmarkörer (OLÄST/OSÄKER) |
|---|---|---|---:|---:|---|
| `W-01` | Titelblad, blank verso, Prooemium och § I (p001–p004) | `p001_pdf001_S, p002_pdf002_L, p003_pdf002_R, p004_pdf003_L` | 418 | 193.4 s | [OLÄST: W-U01; grekiskt ord, sannolikt ὅρον], [OLÄST: W-U02; grekiskt ord, sannolikt ὁρισμόν], [OSÄKER: W-U03; sannolikt ope] |
| `W-02` | § I forts., § II–§ IV (p005–p006) | `p005_pdf003_R, p006_pdf004_L` | 404 | 170.2 s | — |
| `W-03` | § IV forts., § V–§ VII (p007–p009) | `p007_pdf004_R, p008_pdf005_L, p009_pdf005_R` | 609 | 216.6 s | — |
| `W-04` | § VII [VIII, med nihil], § IX–§ XI (p010–p012) | `p010_pdf006_L, p011_pdf006_R, p012_pdf007_L` | 599 | 239.8 s | — |
| `W-05` | § XI forts., § XII–§ XIII (p013–p015) | `p013_pdf007_R, p014_pdf008_L, p015_pdf008_R` | 622 | 206.8 s | — |
| `W-06` | § XIII forts., § XIV–§ XV början (p016–p018) | `p016_pdf009_L, p017_pdf009_R, p018_pdf010_L` | 619 | 213.5 s | — |
| `W-07` | § XV forts. (undantag om negativa definitioner) och § XVI (p019–p020) | `p019_pdf010_R, p020_pdf011_L` | 410 | 152.8 s | — |
| `W-08` | § XVI forts., § XVII–§ XIX (p021–p023) | `p021_pdf011_R, p022_pdf012_L, p023_pdf012_R` | 537 | 201.4 s | — |
| `W-09` | § XIX forts., § XX–§ XXIII (p024–p026) | `p024_pdf013_L, p025_pdf013_R, p026_pdf014_L` | 564 | 167.3 s | — |
| `W-10` | § XXIII forts. och § XXIV, avslutning (p027–p028) | `p027_pdf014_R, p028_pdf015_S` | 228 | 116.5 s | [OSÄKER: W-U04; sannolikt posse] |

## 2. Registrerade OLÄST/OSÄKER-, tolknings- och termfrågor

| Block | Typ | Sid-ID | Markör / ställe | Anteckning |
|---|---|---|---|---|
| `W-01` | `OLÄST` | `p004_pdf003_L` | W-U01 | Grekiskt ord, sannolikt ὅρον |
| `W-01` | `OLÄST` | `p004_pdf003_L` | W-U02 | Grekiskt ord, sannolikt ὁρισμόν |
| `W-01` | `OSÄKER` | `p004_pdf003_L` | W-U03 | Sannolikt ope |
| `W-02` | `OSÄKER` | `p005_pdf003_R` | ingen | Inga direkta osäkerheter i detta block, men kontrollera att distinktionerna mellan perception, idé och apperception konsekvent återges. |
| `W-02` | `OLÄST` | `p006_pdf004_L` | ingen | Kontrollera att termerna 'klar', 'distinkt', 'fullständig' och 'adekvat' används konsekvent enligt textens definitioner. |
| `W-02` | `TERMKONSEKVENS` | `p005_pdf003_R` | ingen | Kontrollera att översättningen av 'ratio' inte faller in i moderna tolkningar av 'förnuft'. |
| `W-03` | `OSÄKER` | `p007_pdf004_R` | α | Not a till § III behöver kontrolleras. |
| `W-03` | `OLÄST` | `p009_pdf005_R` | … | Avslutningen av meningen på s. 7 behöver kontrolleras för fullständighet. |
| `W-04` | `OLÄST` | `p010_pdf006_L` | ingen | Inga uppenbara OCR-fel. |
| `W-04` | `OLÄST` | `p011_pdf006_R` | ingen | Inga uppenbara OCR-fel. |
| `W-04` | `OLÄST` | `p012_pdf007_L` | ingen | Inga uppenbara OCR-fel. |
| `W-04` | `OSÄKER` | `p010_pdf006_L` | a | Hänvisningen till Cartesius Princip. Philosoph. part. 2:a §. 4. bör kontrolleras mot originalet. |
| `W-04` | `OSÄKER` | `p012_pdf007_L` | a | Hänvisningen till (a) i § XI bör kontrolleras mot originalet. |
| `W-05` | `OSÄKER` | `p013_pdf007_R` | § 9. | Kontrollera referensen till § 9 i originalet. |
| `W-05` | `OSÄKER` | `p015_pdf008_R` | (a) | Kontrollera referensen till Wolf. Log. Majori §. 169 i originalet. |
| `W-05` | `TERMKONSEKVENS` | `p013_pdf007_R` | metaforiska termer | Säkerställ konsekvent översättning av 'termini metaphorici' genom hela texten. |
| `W-05` | `OLÄST` | `p013_pdf007_R` | Hela avsnittet | Genomläs avsnittet för att säkerställa att alla nyanser och argument återges korrekt. |
| `W-06` | `OLÄST` | `p016_pdf009_L` | a | Kontrollera referensen till § 169 i Wolfs Logik. |
| `W-06` | `OSÄKER` | `p017_pdf009_R` | definitiones negativas | Kontrollera att översättningen av 'definitiones negativas' är konsekvent genomgående. |
| `W-06` | `OSÄKER` | `p018_pdf010_L` | L. B. | Identifiera vem 'L. B.' refererar till. |
| `W-06` | `TERMKONSEKVENS` | `p018_pdf010_L` | simplex | Kontrollera att 'simplex' konsekvent översätts som 'enkelt' och inte 'simpel'. |
| `W-07` | `OSÄKER` | `p019_pdf010_R` | Inga markerade osäkerheter i källblocket. | Kontrollera att alla termer från termlistan har använts korrekt. |
| `W-07` | `OLÄST` | `p019_pdf010_R` | Inga OLÄST-markörer. | Dubbelkolla att alla citat och originalnoter är korrekt återgivna. |
| `W-07` | `TERMKONSEKVENS` | `p020_pdf011_L` | ’attribut’ | Kontrollera att ’attribut’ används konsekvent i betydelsen av egenskaper som följer av väsensbestämningarna. |
| `W-08` | `OSÄKER` | `p021_pdf011_R` | ingen | Kontrollera om alla sidnummer och avsnittsrubriker är korrekt återgivna. |
| `W-08` | `OLÄST` | `p022_pdf012_L` | ingen | Kontrollera att termerna 'essentialia', 'attributa' och 'modi' konsekvent översätts. |
| `W-08` | `OLÄST` | `p023_pdf012_R` | ingen | Kontrollera att distinktionen mellan nominal och real definition bibehålls genomgående. |
| `W-09` | `OSÄKER` | `p024_pdf013_L` | §. 16. | Kontrollera att alla hänvisningar till § 16 är korrekta och att innehållet stämmer överens. |
| `W-09` | `OSÄKER` | `p025_pdf013_R` | § 4 | Kontrollera att hänvisningen till § 4 är korrekt och att det anförda exemplet är tydligt. |
| `W-09` | `TERMKONSEKVENS` | `p026_pdf014_L` | väsensbestämningar | Säkerställ att termen 'väsensbestämningar' används konsekvent och korrekt genom hela översättningen. |
| `W-10` | `OSÄKER` | `p027_pdf014_R` | [OSÄKER: W-U04; sannolikt posse] | Potentiell läsfel i citatet från Baumeister. Kontrollera originaltrycket. |
| `W-10` | `TERMKONSEKVENS` | `p027_pdf014_R` | realdefinition | Kontrollera att begreppet realdefinition används konsekvent i enlighet med underlagets definition. |
| `W-10` | `TERMKONSEKVENS` | `p027_pdf014_R` | nominaldefinition | Kontrollera att begreppet nominaldefinition används konsekvent i enlighet med underlagets definition. |
