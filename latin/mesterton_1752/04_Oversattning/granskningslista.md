# Om metafysikens nytta och nödvändighet. Första delen — Gransknings- och täckningslista

> **Verk:** Mesterton 1752 — *Om metafysikens nytta och nödvändighet. Första delen*  
> **Underlagsversion:** `Fria_Klassiker_Fyra_Oversattningsunderlag_v0.1`  
> **Faktisk modell:** `gemma3:27b` (Ollama digest `6be2e2ba6843`)  
> **Inställningar:** `temperature=0.1`, `num_ctx=32768`, `num_predict=8192`  
> **Kördatum (UTC):** `2026-12-21T11:08:53.940975+00:00`  
> **Status:** Första maskinöversättningsutkast för mänsklig granskning (ej publiceringsgodkänt).

---

## 1. Översatta block och källtäckning

| Block | Avsnitt | Sid-ID | Källord | Körtid | Källmarkörer (OLÄST/OSÄKER) |
|---|---|---|---:|---:|---|
| `M-01` | Titelblad, latinsk dedikation och tysk dedikation (p001–p004) | `p001_pdf001_S, p002_pdf002_L, p003_pdf002_R, p004_pdf003_L` | 706 | 222.4 s | [OSÄKER M-D04-01: läsningen Stofft behöver en andra kontroll] |
| `M-02` | § I (p005–p006, inkl. Gottsched-citat och originalnoter M-N01–M-N03) | `p005_pdf003_R, p006_pdf004_L` | 325 | 162.9 s | [OSÄKER M-N01-TITEL: återgivning av den förkortade titeln, ingen bibliografisk upplösning fastställd.] |
| `M-03` | § II (p006–p008, inkl. senten-tiam och tyskt Smeitzel-citat) | `p006_pdf004_L, p007_pdf004_R, p008_pdf005_L` | 340 | 142.1 s | [OSÄKER M-N05-TITEL: tryckets sista titelord, behåll hänvisningen utan konstruerad modern titel.] |
| `M-04` | § III–§ IV (p008–p009, inkl. Wallerius-citat och not M-N06) | `p008_pdf005_L, p009_pdf005_R` | 315 | 153.7 s | [OSÄKER M-III-01: första bokstaven i homoneitates behöver andra kontroll] |
| `M-05` | § V–§ VII samt avslutande § VIII-markör (p010–p012) | `p010_pdf006_L, p011_pdf006_R, p012_pdf007_S` | 532 | 204.2 s | [OSÄKER M-N07-TITEL: den tryckta läsningen förefaller ventate; skriv inte in en annan titel som om den stod i trycket. Möjlig avsedd bibliografisk titel kan diskuteras separat.], [OSÄKER M-VI-01: adjuverint förefaller vara den tryckta läsningen; möjlig läsning/adekvat emendation adiverint får endast diskuteras som förslag, inte införas tyst.] |

## 2. Registrerade OLÄST/OSÄKER-, tolknings- och termfrågor

| Block | Typ | Sid-ID | Markör / ställe | Anteckning |
|---|---|---|---|---|
| `M-01` | `OLÄST` | `p004_pdf003_L` | M-D04-01: läsningen Stofft behöver en andra kontroll | Kontrollera läsningen av 'Stofft' i den tyska dedikationen. |
| `M-01` | `TERMKONSEKVENS` | `p001_pdf001_S` | Metaphysica | Kontrollera att 'metafysik' används konsekvent genom hela översättningen. |
| `M-01` | `TOLKNING` | `p002_pdf002_L` | Åsheda | Kontrollera att ortnamnet återges korrekt genomgående. |
| `M-02` | `OLÄST` | `p005_pdf003_R` | M-N01-TITEL | Återgivning av den förkortade titeln, ingen bibliografisk upplösning fastställd. |
| `M-02` | `TERMKONSEKVENS` | `p005_pdf003_R` | scientiarum genus | Kontrollera konsekvent användning av 'vetenskap' vs. 'disciplin' genom hela texten. |
| `M-02` | `TOLKNING` | `p006_pdf004_L` | inane | Kontrollera om 'tom' eller 'värdelös' är den bästa översättningen i detta sammanhang. |
| `M-03` | `OSÄKER` | `p008_pdf005_L` | M-N05-TITEL | Tryckets sista titelord, behåll hänvisningen utan konstruerad modern titel. |
| `M-03` | `OLÄST` | `p006_pdf004_L` | ingen | Kontrollera att alla latinska termer är konsekvent översatta. |
| `M-03` | `OLÄST` | `p007_pdf004_R` | ingen | Kontrollera att det tyska citatet är korrekt återgivet och förstås. |
| `M-03` | `TERMKONSEKVENS` | `p008_pdf005_L` | ingen | Kontrollera att 'prioritet' används konsekvent i betydelsen begreppslig prioritet och inte tidsmässig. |
| `M-04` | `OSÄKER` | `p008_pdf005_L` | M-III-01 | Första bokstaven i 'homoneitates' behöver verifieras. |
| `M-04` | `TERMKONSEKVENS` | `p008_pdf005_L` | homoneitates | Kontrollera att termen översätts konsekvent genom hela texten. |
| `M-04` | `TOLKNING` | `p009_pdf005_R` | principis instar dirigat | Kontrollera att tolkningen av denna metafor som 'styr' är korrekt och att den fångar den avsedda betydelsen. |
| `M-05` | `OLÄST` | `p010_pdf006_L` | M-N07 | Kontrollera bibliografisk titel för 'ventate scientiarum'. |
| `M-05` | `OSÄKER` | `p012_pdf007_S` | M-VI-01 | Bedöm om 'adjuverint' ska ersättas med 'adiverint'. |
