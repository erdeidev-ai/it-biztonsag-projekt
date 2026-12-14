# Projektfeladat – Haladási dokumentáció (1–2. fázis)
**Téma:** IT-biztonság és megtévesztési technikák (social engineering)  
**Iskola:** Simonyi Károly Technikum és Szakképző Iskola  
**Szakma:** Informatikai rendszer- és alkalmazás-üzemeltető technikus (35 tanóra)  
**Dátum:** 2026. december 11.

---

## 1. Csoportadatok és projektterv

* **Csoportnév:** `13/C legjobbjai (csak szerényen)`
* **Csoporttagok és fő felelősségi körök:**
  * **`[1. tag neve – Erdei Zoltán]`:** Projektkoordináció, Python jelszógenerátor fejlesztése és tesztelése, GitHub-tárhely kezelése
  * **`[2. tag neve - Horváth Gábor]`:** Kutatás (jelszóbiztonság, MFA, social engineering technikák), forrásjegyzék, tartalmi szövegek
  * **`[3. tag neve – Szabó Marcell]`:** HTML5/CSS/Bootstrap reszponzív weboldal felépítése, képek és prezentáció

### Alapvető biztonsági és etikai szabályok
* A megtévesztési technikákat kizárólag védekezési és szemléltetési céllal mutatjuk be; valós személyen vagy rendszeren kipróbálni tilos.
* Valódi jelszót vagy érzékeny adatot nem teszünk sem a forráskódba, sem a GitHub-tárhelyre.

### Ütemterv

| Szakasz | Feladatok | Felelős(ök) | Tervezett időkeret | Státusz |
| :--- | :--- | :--- | :--- | :--- |
| **1. Projektindítás és terv** | Csoportnév, szerepek felosztása, TKM (1–2. oszlop), GitHub-tárhely és megosztott mappa létrehozása | Minden tag | 1–5. tanóra | **Folyamatban / Kész** |
| **2. Információgyűjtés** | Erős jelszó ismérvei, jelszókezelők, MFA; ≥5 social engineering technika (működés, példa, jelek, védekezés); ≥3 hiteles forrás (pl. OWASP) | `[Horváth Gábor]` | Következő lépés |
| **3. Python jelszógenerátor** | Egyéni prototípusok, közös legjobb verzió (`secrets`, ≥12 karakter, választható karakterkészletek, hibakezelés, kommentek, tesztesetek) | `[Erdei Zoltán]` |Alapvázlat kész |
| **4. Weboldal (HTML5/CSS/BS)** | Oldalvázlat, ≥4 oldal/szekció, saját CSS, Bootstrap rács + ≥3 komponens, alt szövegek, képforrások | `[Szabó Marcell]` | 21–28. tanóra | Tervezett |
| **5. Teszt, doksi, prezentáció** | Böngészős DevTools-ellenőrzés, README véglegesítése, munkanaplók, 8–12 diás előadás + élő demó, 3–2–1 értékelés és TKM 3. oszlop | Minden tag |

---

## 2. Egyéni TKM-táblázat (1–2. oszlop)

**Tanuló neve:** `[Erdei Zoltán]`

| Tudom | Kíváncsi vagyok | Megtanultam |
| :--- | :--- | :--- |
| Az erős jelszó hosszabb (legalább 12 karakter) és többféle karaktert tartalmaz. | Hogyan működik pontosan a Python `secrets` modul a hagyományos `random` modulhoz képest? | |
| A többtényezős hitelesítés (MFA/2FA) extra védelmet ad akkor is, ha kiszivárog a jelszó. | Milyen támadások léteznek maga az MFA ellen (pl. MFA fatigue / jóváhagyás-bombázás), és hogyan lehet védekezni ellenük? | |
| Az adathalász (phishing) e-mailek gyakran sürgetnek és gyanús linkre irányítanak. | Hogyan ismerhető fel a célzott adathalászat (spear phishing), a vishing és a deepfake hangklónozás? | |
| A jelszókezelők segítenek abban, hogy ne használjuk ugyanazt a jelszót több oldalon. | Hogyan lehet egy weboldalt Bootstrappel úgy felépíteni, hogy mobilon és gépen is átláthatóan mutassa be a védekezési lépéseket? |
