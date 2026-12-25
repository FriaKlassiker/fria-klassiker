# 12_Bilmark_1778_De_libertate_civili — Gransknings- och täckningslista

> **Verk:** `12_Bilmark_1778_De_libertate_civili`  
> **Underlagsversion:** `v0.1`  
> **Faktisk modell:** `gemma3:27b` (Ollama digest `6be2e2ba6843`)  
> **Inställningar:** `temperature=0.1`, `num_ctx=32768`, `num_predict=8192`  
> **Kördatum (UTC):** `2026-12-24T21:37:24.948636+00:00`  
> **Status:** Första maskinöversättningsutkast för mänsklig granskning (ej publiceringsgodkänt).

---

## 1. Översatta block och källtäckning

| Block | Avsnitt | Sid-ID | Källord | Körtid | Källmarkörer (OLÄST/OSÄKER) |
|---|---|---|---:|---:|---|
| `W12-01` | Sidor p001_pdf001_L–p006_pdf003_R | `p001_pdf001_L, p002_pdf001_R, p003_pdf002_L, p004_pdf002_R, p005_pdf003_L, p006_pdf003_R` | 688 | 79.7 s | [OSÄKER: B-DED2-01; trycket har "iufortunii" med upp-och-nervänt n, avsett "infortunii"] |
| `W12-02` | Sidor p007_pdf004_L–p008_pdf004_R | `p007_pdf004_L, p008_pdf004_R` | 505 | 184.5 s | [OSÄKER: B-II-01; trycket har "actlonibus", uppenbart sättfel för "actionibus"] |
| `W12-03` | Sidor p009_pdf005_L–p010_pdf005_R | `p009_pdf005_L, p010_pdf005_R` | 561 | 226.6 s | [OSÄKER: B-IV-01; trycket har "conſiſtic", uppenbart sättfel för "consistit"], [OSÄKER: B-IV-02; trycket har "ſed", troligt sättfel för "seu" ("eller / det vill säga"); styr meningsbyggnaden i uppräkningen av falska frihetskriterier], [OSÄKER: B-IV-03; trycket har "civiſis", sättfel för "civilis"] |
| `W12-04` | Sidor p011_pdf006_L–p012_pdf006_R | `p011_pdf006_L, p010_pdf005_R, p012_pdf006_R` | 582 | 246.6 s | — |
| `W12-05` | Sidor p013_pdf007_L–p014_pdf007_R | `p013_pdf007_L, p014_pdf007_R` | 504 | 264.3 s | [OSÄKER: B-VI-01; trycket har "diſere", uppenbart sättfel för "dicere" ("säga")] |
| `W12-06` | Sidor p015_pdf008_L–p016_pdf008_R | `p015_pdf008_L, p013_pdf007_L, p016_pdf008_R` | 581 | 250.4 s | [OSÄKER: B-VII-01; trycket har "Ptincipatus", uppenbart sättfel för "Principatus"] |
| `W12-07` | Sidor p017_pdf009_S | `p017_pdf009_S` | 184 | 131.9 s | — |

## 2. Registrerade OLÄST/OSÄKER-, tolknings- och termfrågor

| Block | Typ | Sid-ID | Markör / ställe | Anteckning |
|---|---|---|---|---|
| `W12-01` | `OSÄKER` | `p004_pdf002_R` | B-DED2-01 | Tryckfel 'iufortunii' istället för 'infortunii' |
| `W12-01` | `OLÄST` | `p006_pdf003_R` | §. I. | Kontrollera om korrekt sidbrytning och paragrafindelning. |
| `W12-02` | `OSÄKER` | `p007_pdf004_L` | B-II-01 | Tryckfel 'actlonibus' korrigerat till 'actionibus' i kommentar. |
| `W12-02` | `OLÄST` | `p008_pdf004_R` | Ingen | Kontrollera att alla citat och referenser är korrekt återgivna. |
| `W12-03` | `OSÄKER` | `p009_pdf005_L` | B-IV-01 | Tryckfel: 'conſiſtic' istället för 'consistit' |
| `W12-03` | `OSÄKER` | `p010_pdf005_R` | B-IV-02 | Möjligt tryckfel: 'ſed' istället för 'seu' |
| `W12-03` | `OSÄKER` | `p010_pdf005_R` | B-IV-03 | Tryckfel: 'civiſis' istället för 'civilis' |
| `W12-03` | `OLÄST` | `p009_pdf005_L` | Hela avsnittet | Kontrollera terminologin och stilvalen noggrant. |
| `W12-03` | `OLÄST` | `p010_pdf005_R` | Hela avsnittet | Kontrollera terminologin och stilvalen noggrant. |
| `W12-04` | `OSÄKER` | `p011_pdf006_L` | B-IV-03 | Tryckfel 'civiſis' istället för 'civilis' |
| `W12-04` | `OLÄST` | `p012_pdf006_R` | Ingen | Kontrollera franska citat i not B-N03 noggrant. |
| `W12-04` | `TERMKONSEKVENS` | `p011_pdf006_L` | servitus civilis | Kontrollera att termen 'medborgerlig träldom' används konsekvent. |
| `W12-04` | `TERMKONSEKVENS` | `p012_pdf006_R` | independentia | Kontrollera att termen 'oavhängighet' används konsekvent. |
| `W12-05` | `OSÄKER` | `p013_pdf007_L` | B-VI-01 | Tryckfel: 'diſere' istället för 'dicere' ('säga'). |
| `W12-05` | `OLÄST` | `p013_pdf007_L` | NOT B-N04 | Kontrollera referensen till Propertius. |
| `W12-05` | `OLÄST` | `p013_pdf007_L` | NOT B-N05 | Kontrollera referensen till Livius. |
| `W12-05` | `OLÄST` | `p013_pdf007_L` | NOT B-N06 | Kontrollera referensen till Anacharsis. |
| `W12-06` | `OSÄKER` | `p015_pdf008_L` | B-VII-01 | Tryckfel 'Ptincipatus' korrigerat till 'Principatus' |
| `W12-06` | `OLÄST` | `p015_pdf008_L` | Originalnot B-N04 | Kontrollera referensen. |
| `W12-06` | `OLÄST` | `p015_pdf008_L` | Originalnot B-N05 | Kontrollera referensen. |
| `W12-06` | `OLÄST` | `p015_pdf008_L` | Originalnot B-N06 | Kontrollera referensen. |
| `W12-06` | `OLÄST` | `p015_pdf008_L` | Originalnot B-N07 | Kontrollera referensen. |
| `W12-07` | `OSÄKER` | `p017_pdf009_S` | Inga återstående markeringar. | Texten är fullständigt översatt. |
| `W12-07` | `OLÄST` | `p017_pdf009_S` | Inga återstående markeringar. | Texten är fullständigt översatt. |
