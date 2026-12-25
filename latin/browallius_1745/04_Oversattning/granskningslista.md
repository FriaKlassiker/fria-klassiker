# 14_Browallius_1745_De_virtutibus — Gransknings- och täckningslista

> **Verk:** `14_Browallius_1745_De_virtutibus`  
> **Underlagsversion:** `v0.1`  
> **Faktisk modell:** `gemma3:27b` (Ollama digest `6be2e2ba6843`)  
> **Inställningar:** `temperature=0.1`, `num_ctx=32768`, `num_predict=8192`  
> **Kördatum (UTC):** `2026-12-24T23:07:33.858632+00:00`  
> **Status:** Första maskinöversättningsutkast för mänsklig granskning (ej publiceringsgodkänt).

---

## 1. Översatta block och källtäckning

| Block | Avsnitt | Sid-ID | Källord | Körtid | Källmarkörer (OLÄST/OSÄKER) |
|---|---|---|---:|---:|---|
| `W14-01` | Sidor p001_pdf001_S–p003_pdf002_R | `p001_pdf001_S, p002_pdf002_L, p003_pdf002_R` | 434 | 272.7 s | — |
| `W14-02` | Sidor p004_pdf003_L–p005_pdf003_R | `p004_pdf003_L, p005_pdf003_R` | 509 | 233.9 s | [OSÄKER: B-D05-01; trycket har "EDEN", sannolikt tryckfel för "EDER"] |
| `W14-03` | Sidor p006_pdf004_L–p008_pdf005_L | `p006_pdf004_L, p007_pdf004_R, p008_pdf005_L` | 550 | 180.6 s | [OSÄKER: B-D06-01; trycket har "Kapade", sannolikt tryckfel för "skapade"] |
| `W14-04` | Sidor p009_pdf005_R–p011_pdf006_R | `p009_pdf005_R, p010_pdf006_L, p011_pdf006_R` | 600 | 296.0 s | [OSÄKER: B-I02-01; trycket har "reprehenduntur", sannolikt tryckfel för "deprehenduntur"] |
| `W14-05` | Sidor p012_pdf007_L–p014_pdf008_L | `p012_pdf007_L, p013_pdf007_R, p014_pdf008_L` | 592 | 271.0 s | [OSÄKER: B-I05-01; trycket har "MEDEMNUS", sannolikt åsyftas Menedemus från Eretria] |
| `W14-06` | Sidor p015_pdf008_R–p017_pdf009_R | `p015_pdf008_R, p016_pdf009_L, p017_pdf009_R` | 647 | 282.1 s | — |
| `W14-07` | Sidor p018_pdf010_L–p020_pdf011_L | `p018_pdf010_L, p019_pdf010_R, p020_pdf011_L` | 635 | 336.8 s | — |
| `W14-08` | Sidor p021_pdf011_R–p024_pdf013_S | `p021_pdf011_R, p022_pdf012_L, p023_pdf012_R, p024_pdf013_S` | 633 | 236.1 s | [OSÄKER: B-G22-01; trycket har "tuojurs" för "toujours" och nedan "compler" för "combler"] |

## 2. Registrerade OLÄST/OSÄKER-, tolknings- och termfrågor

| Block | Typ | Sid-ID | Markör / ställe | Anteckning |
|---|---|---|---|---|
| `W14-01` | `OSÄKER` | `p005_pdf003_R` | B-D05-01 | Tryckfel? 'EDEN' istället för 'EDER'? |
| `W14-01` | `OSÄKER` | `p006_pdf004_L` | B-D06-01 | ’Kapade’ istället för ’skapade’? |
| `W14-01` | `OSÄKER` | `p009_pdf005_R` | B-I02-01 | ’reprehenduntur’ istället för ’deprehenduntur’? |
| `W14-01` | `OSÄKER` | `p013_pdf007_R` | B-I05-01 | ’MEDEMNUS’ istället för ’Menedemos’? |
| `W14-01` | `OSÄKER` | `p022_pdf012_L` | B-G22-01 | Tryckfel i fransk text: 'tuojurs'/'compler'? |
| `W14-02` | `OSÄKER` | `p005_pdf003_R` | B-D05-01 | Tryckfel 'EDEN' istället för 'EDER'? |
| `W14-02` | `TERMKONSEKVENS` | `p004_pdf003_L` | harmonialisk öfwerensstämmelse | Kontrollera att 'harmoni' används konsekvent som översättning av 'consensus'. |
| `W14-03` | `OSÄKER` | `p005_pdf003_R` | B-D05-01 | Möjligt tryckfel 'EDEN' istället för 'EDER'. |
| `W14-03` | `OSÄKER` | `p006_pdf004_L` | B-D06-01 | Möjligt tryckfel 'Kapade' istället för 'skapade'. |
| `W14-04` | `OSÄKER` | `p009_pdf005_R` | B-I02-01 | Tryckfel 'reprehenduntur'? |
| `W14-04` | `OSÄKER` | `p005_pdf003_R` | B-D05-01 | Oklar namnform |
| `W14-04` | `OSÄKER` | `p006_pdf004_L` | B-D06-01 | Oklar ordform |
| `W14-04` | `OSÄKER` | `p013_pdf007_R` | B-I05-01 | Oklar namnform |
| `W14-04` | `OSÄKER` | `p022_pdf012_L` | B-G22-01 | Tryckfel i fransk text |
| `W14-05` | `OSÄKER` | `p013_pdf007_R` | B-I05-01 | Trycket har "MEDEMNUS", sannolikt åsyftas Menedemus från Eretria. Se kommentar K-I05-01. |
| `W14-05` | `TERMKONSEKVENS` | `p012_pdf007_L` | virtutes intellectuales | Kontrollera att 'intellektuella dygder' används konsekvent. |
| `W14-05` | `TERMKONSEKVENS` | `p012_pdf007_L` | virtutes morales | Kontrollera att 'moraliska dygder' används konsekvent. |
| `W14-06` | `TERMKONSEKVENS` | `p015_pdf008_R` | Per nexum | Kontrollera att 'samband' används konsekvent för 'nexus' genom hela översättningen. |
| `W14-06` | `TOLKNING` | `p016_pdf009_L` | Aristotelescitatet | Kontrollera att översättningen av Aristoteles citat är korrekt och att den fångar den filosofiska nyansen. |
| `W14-06` | `TERMKONSEKVENS` | `p017_pdf009_R` | sub ratione boni | Kontrollera att 'under sken av det goda' används konsekvent för 'sub ratione boni'. |
| `W14-07` | `OSÄKER` | `p005_pdf003_R` | B-D05-01 | Tryckfel i 'uti EDEN widare Gynnande åtancka'? 'Eder'? |
| `W14-07` | `OSÄKER` | `p006_pdf004_L` | B-D06-01 | Tryckfel i 'bland Kapade tingen'? 'skapade'? |
| `W14-07` | `OSÄKER` | `p009_pdf005_R` | B-I02-01 | Tryckfel i 'reprehenduntur'? 'deprehenduntur'? |
| `W14-07` | `OSÄKER` | `p013_pdf007_R` | B-I05-01 | Namnform 'MEDEMNUS ERETRIENSIS'? Menedemos från Eretria? |
| `W14-07` | `OSÄKER` | `p022_pdf012_L` | B-G22-01 | Tryckfel i fransk gratulation 'tuojurs'/'compler'? Behöver verifieras. |
| `W14-08` | `OSÄKER` | `p022_pdf012_L` | B-G22-01 | Tryckfel i fransk text: 'tuojurs' för 'toujours' och 'compler' för 'combler'. |
