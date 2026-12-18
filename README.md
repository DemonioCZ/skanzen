# Skanzen Strážnice – redesign webu

- `nahled/` – statický grafický náhled (HTML/CSS), nasazuje se na Netlify (viz `netlify.toml`).
- `zdroj-nahledu/` – skripty, které stránky náhledu generují (`python3 zdroj-nahledu/gen.py zdroj-nahledu/p_index.py`).

Náhled obsahuje ukázková data. Písmo Basier Circle je licencované pro Skanzen Strážnice, nepoužívat jinde.

## Jak náhled spustit u sebe

Náhled je hotový statický web, nic se nesestavuje ani neinstaluje. Celý je ve složce `nahled/`.

1. Stáhněte repozitář (Code → Download ZIP) a rozbalte ho.
2. Ve složce `nahled` spusťte jednoduchý webový server, například `python3 -m http.server 8000`.
3. Otevřete http://localhost:8000.

Stránky jdou otevřít i dvojklikem na `index.html`. Odkazy na stránky objektů (`areal/objekt-xx/`) ale fungují jen přes webový server, stejně jako na Netlify.
