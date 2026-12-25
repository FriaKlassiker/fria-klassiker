# 04_Hassel_1736_De_criterio_veritatis — Gransknings- och täckningslista

> **Verk:** `04_Hassel_1736_De_criterio_veritatis`  
> **Underlagsversion:** `v0.1`  
> **Faktisk modell:** `gemma3:27b` (Ollama digest `6be2e2ba6843`)  
> **Inställningar:** `temperature=0.1`, `num_ctx=32768`, `num_predict=8192`  
> **Kördatum (UTC):** `2026-12-24T21:12:51.037120+00:00`  
> **Status:** Första maskinöversättningsutkast för mänsklig granskning (ej publiceringsgodkänt).

---

## 1. Översatta block och källtäckning

| Block | Avsnitt | Sid-ID | Källord | Körtid | Källmarkörer (OLÄST/OSÄKER) |
|---|---|---|---:|---:|---|
| `W04-01` | Sidor p001_pdf001_S–p007_pdf004_R | `p001_pdf001_S, p002_pdf002_L, p003_pdf002_R, p004_pdf003_L, p005_pdf003_R, p006_pdf004_L, p007_pdf004_R` | 665 | 475.1 s | [OSÄKER: H-DED-01; trycket har "HUMBRE", avser historiskt Växjöbiskopen Gustaf Adolf Humble (1674–1741)] |
| `W04-02` | Sidor p008_pdf005_L–p014_pdf008_L | `p008_pdf005_L, p009_pdf005_R, p010_pdf006_L, p011_pdf006_R, p012_pdf007_L, p013_pdf007_R, p014_pdf008_L` | 622 | 575.7 s | — |
| `W04-03` | Sidor p015_pdf008_R–p021_pdf011_R | `p015_pdf008_R, p016_pdf009_L, p017_pdf009_R, p018_pdf010_L, p019_pdf010_R, p020_pdf011_L, p021_pdf011_R` | 693 | 465.8 s | [OSÄKER: H-III-01; trycket har "extenu-" (s. 8) med kustod "ave-" följt av "verit" (s. 9), bortfallet "a" för "extenuaverit"], [OSÄKER: H-III-02; trycket har "bovis" (oxe) i stället för väntat "equi" (häst) för kentaur; bevaras som tryckt] |
| `W04-04` | Sidor p022_pdf012_L–p028_pdf015_L | `p022_pdf012_L, p023_pdf012_R, p024_pdf013_L, p025_pdf013_R, p026_pdf014_L, p027_pdf014_R, p028_pdf015_L` | 645 | 471.7 s | — |
| `W04-05` | Sidor p029_pdf015_R–p034_pdf018_S | `p029_pdf015_R, p030_pdf016_L, p031_pdf016_R, p032_pdf017_L, p033_pdf017_R, p034_pdf018_S` | 612 | 435.0 s | [OSÄKER: H-VII-01; trycket har "Hæ", avser grammatiskt "Hæc" syftande på ratio] |

## 2. Registrerade OLÄST/OSÄKER-, tolknings- och termfrågor

| Block | Typ | Sid-ID | Markör / ställe | Anteckning |
|---|---|---|---|---|
| `W04-01` | `OSÄKER` | `p002_pdf002_L` | HUMBRE | Tryckfel, bekräftat. |
| `W04-01` | `OSÄKER` | `p004_pdf003_L` | Frakturtext | Behöver noggrann läsning för arkaismer och stil. |
| `W04-01` | `OSÄKER` | `p006_pdf004_L` | Frakturtext | Behöver noggrann läsning för arkaismer och stil. |
| `W04-01` | `TERMKONSEKVENS` | `p007_pdf004_R` | criterium veritatis | Kontrollera konsekvent användning av 'sanningskriterium' genom hela översättningen. |
| `W04-02` | `OSÄKER` | `p007_pdf004_R` | arksignatur A och kustod "hibe-" | Kontrollera att borttagningen av arksignatur och kustod är korrekt. |
| `W04-02` | `OSÄKER` | `p008_pdf005_L` | "ad-" + "hibemus" = "adhibemus" | Kontrollera att rekonstruktionen av "adhibemus" är korrekt. |
| `W04-02` | `OSÄKER` | `p009_pdf005_R` | arksignatur A2 och kustod "aliis" | Kontrollera att borttagningen av arksignatur och kustod är korrekt. |
| `W04-02` | `OSÄKER` | `p011_pdf006_R` | kustod "sen-" | Kontrollera att borttagningen av kustod är korrekt. |
| `W04-02` | `OSÄKER` | `p012_pdf007_L` | "præ-" + "sentem" = "præsentem" | Kontrollera att rekonstruktionen av "præsentem" är korrekt. |
| `W04-02` | `OSÄKER` | `p013_pdf007_R` | "crite-" + "rium" = "criterium" | Kontrollera att rekonstruktionen av "criterium" är korrekt. |
| `W04-02` | `OSÄKER` | `p014_pdf008_L` | "i-" + "psa" = "ipsa" | Kontrollera att rekonstruktionen av "ipsa" är korrekt. |
| `W04-02` | `TOLKNING` | `p014_pdf008_L` | Kentaur-exemplet | Kontrollera att tolkningen av kentaur-exemplet som en illustration av begreppsbildning är korrekt. |
| `W04-02` | `TERMKONSEKVENS` | `Alla` | Veritas | Säkerställ konsekvent användning av "sanning" som översättning av "veritas". |
| `W04-03` | `OSÄKER` | `p015_pdf008_R` | H-III-01 | Tryckfel "extenu-" och "verit" |
| `W04-03` | `OSÄKER` | `p015_pdf008_R` | H-III-02 | Kentaur med oxe istället för häst |
| `W04-03` | `TOLKNING` | `p016_pdf009_L` | ingen | Kontrollera kartesianernas argument om sinnens tillförlitlighet. |
| `W04-03` | `TERMKONSEKVENS` | `p018_pdf010_L` | ingen | Säkerställ konsekvent användning av "klar och distinkt". |
| `W04-03` | `TOLKNING` | `p020_pdf011_L` | ingen | Kontrollera förståelsen av Tschirnhausens begrepp om begriplighet. |
| `W04-04` | `OSÄKER` | `p022_pdf012_L` | Kustod 'mi-' | Borttagen i trycket. |
| `W04-04` | `OSÄKER` | `p023_pdf012_R` | judicu | Korrekt form är 'judicii'. |
| `W04-04` | `OSÄKER` | `p027_pdf014_R` | pareat | Korrekt form är 'pateat'. Vanligt OCR-fel. |
| `W04-05` | `OSÄKER` | `p029_pdf015_R` | H-VII-01 | Tryckfel 'Hæ' istället för 'Hæc' (syftande på ratio). |
| `W04-05` | `TERMKONSEKVENS` | `p030_pdf016_L` | observationem | Kontrollera konsekvent användning av 'observation' vs. 'erfarenhet'. |
| `W04-05` | `TOLKNING` | `p033_pdf017_R` | ratio nihilominus supremus veritatis judex maneret | Kontrollera att formuleringen 'förnuftet ändå förblir sanningens högsta domare' fångar den logiska implikationen korrekt. |
