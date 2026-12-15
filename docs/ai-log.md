# AI log

Za svako značajnije korištenje AI alata dodaj jedan zapis (najnoviji na vrh). Ne treba roman — tri do pet rečenica je dovoljno.

Ocjenjuje se **iskrenost i kritičnost**, ne koliko si AI koristio.

---

## Predložak

### YYYY-MM-DD · lab-XX · kratki naslov

- **Alat:** (npr. ChatGPT, Claude, Copilot, Cursor)
- **Za što:** što si tražio
- **Što je predložio:** ukratko ili poveznica na commit
- **Što sam provjerio / ispravio:** što nije radilo, što si promijenio, kako si testirao
- **Što sam naučio:**

---

## Zapisi

<!-- Tvoji zapisi ispod ove linije. -->

### 2026-11-02 · lab-02 · Ime .sh datoteke -> `"$0"`

- **Alat:** Claude - Haiku 5.5
- **Za što:** Kako dobiti ime .sh datoteke?
- **Što je predložio:** Uporaba `"$0"`
- **Što sam provjerio / ispravio:** Testirao sam sa `echo "$0"`
- **Što sam naučio:** Postoje posebni parametri koji vraćaju ili rade razne stvari (kao npr. pozicijski argumenti, broj argumenata, izlazni status posljednje naredbe, itd).

---

### 2026-11-02 · lab-02 · Izostavljanje apsolutne putanje kod `tar` -> `-C DIR`

- **Alat:** Claude - Haiku 5.5
- **Za što:** Kako spakirati direktorij `docs/` bez da se spakira njegova cijela apsolutna putanja?
- **Što je predložio:** Uporaba `tar` s `-C DIR` zastavicom
- **Što sam provjerio / ispravio:** Morao sam promijeniti ciljani direktorij za zastavicu, prvo ulazi u roditeljski direktorij `target_direktorij/..` umjesto `target_direktorij`
- **Što sam naučio:** `-C DIR` zastavica se koristi da bi `tar` prvo ušao u ciljani direktorij, prije nego što počne sa pakiranjem. Sve što slijedi tražiti će relativno u toj mapi, tako da arhiva neće imati apsolutnu putanju.

---

### 2026-11-02 · lab-02 · Izostavljanje mapa sa Git-a -> `.gitignore`

- **Alat:** Claude - Haiku 5.5
- **Za što:** Kako ignorirati mapu backup_docs/ u Git-u?
- **Što je predložio:** Dodati mapu u `.gitignore`
- **Što sam provjerio / ispravio:** Sintaksa pisanja unutar `.gitignore`-a, provjera ako se nalazi u korijenu i provjerio sa `git status`
- **Što sam naučio:** `.gitignore` je posebno namijenjen kako bi mogli izostaviti određene stvari sa Git-a. Mora se nalaziti u korijenu repo-a da bi vrijedio za cijeli projekt.

---

&nbsp;

&nbsp;

---

### 2026-11-13 · lab-03 · Brojač posjeta u `Redis`-u

- **Alat:** Claude - Haiku 5.5
- **Za što:** Kako napraviti brojač posjeta pomoću `Redis`-a?
- **Što je predložio:** Koristiti `cache.incr("visits")` u route-u `/`.
- **Što sam provjerio / ispravio:** Provjerio sam kako točno funkcionira deklariranje ključa i inkrementiranje postojećeg.
- **Što sam naučio:** Ako ključ ne postoji u `Redis`-u, on se pri prvome pozivu deklarira, inače se inkrementira.

---

### 2026-11-13 · lab-03 · Insertanje primjera recapata u `lifespan`

- **Alat:** Claude - Haiku 5.5
- **Za što:** Kako ubaciti recepte u bazu pri pokretanju aplikacije?
- **Što je predložio:** U `lifespan`-u prije `yield`-a prebrojati retke, i ako vrati 0 - izvršiti `INSERT`.
- **Što sam provjerio / ispravio:** Morao sam popraviti shemu, imena stupaca nisu bila konzistentna sa starom shemom.
- **Što sam naučio:**  U `lifespan`-u se sve prije `yield` naredbe izvršava pri pokretanju aplikacije, a sve nakon se izvršava pri gašenju aplikacije. U PostgreSQL-u se tekst piše u jednostrukim navodnicima.

---

### 2026-11-13 · lab-03 · Učitavanje `.env` pomoću paketa `python-dotenv`

- **Alat:** Claude - Haiku 5.5
- **Za što:** Zašto `make test` pada (`/health` vraća `503`), a `make run` radi i aplikacija se u pregledniku ponaša ispravno?
- **Što je predložio:** Instalirati `python-dotenv` i dodati `load_dotenv()` na vrh `main.py`
- **Što sam provjerio / ispravio:** Testovi (`make test`) nisu vidjeli varijable iz `.env`, jedino je `make run` vidio zbog `--env-file`.
- **Što sam naučio:** `load_dotenv()` ne vraća nikakve vrijednosti, samo ih upisuje u Python okolinu procesa.

---

### 2026-11-13 · lab-03 · `.mappings()` i `.all()`

- **Alat:** Claude - Haiku 5.5
- **Za što:** Čemu služe `.mappings()` i `.all()` u `connection.execute(...)`?
- **Što sam naučio:** Rezultati dobiveni iz baze nisu Python objekti, pa zato koristimo `.mappings()` da dobivene redove promijenimo u objekte kojima se pristupa po imenu stupca, a `.all()` učitava sve redove odjednom u Python listu - ovo je sigurno koristiti čak i nakon zatvaranja `connection`-a.

---

### 2026-11-13 · lab-03 · CI na GitHubu i PostgreSQL/Redis servisi

- **Alat:** Claude - Haiku 5.5
- **Za što:** Zašto GitHub Actions CI pada na testovima koji provjeravaju `/health`, i kako to popraviti u `.github/workflows/ci.yml`?
- **Što je predložio:** Dodati `services` za `postgres:16` i `redis:7` u job, sa `pg_isready` health provjerom i u korak `Test` proslijediti `POSTGRES_*` i `REDIS_URL` kao `env`.
- **Što sam provjerio / ispravio:** CI na runner-u nema Redis ni PostgreSQL jer su lokalno pokrenuti u Dockeru, a `.env` nije u gitu. Lozinka za `POSTGRES_PASSWORD` ne mora biti ista kao i u `.env`, ali mora biti ista i u `services` i u `test`-u.
- **Što sam naučio:** Varijable iz `.env` ne postoje na runner-u, pa ih treba eksplicitno postaviti. Lozinka PostgreSQL-a ne mora biti jednaka u `ci.yml` kao i u `.env`, bitno da su jednake na dijelu gdje su servisi i dio gdje je test.

---

&nbsp;

&nbsp;

---

### 2026-11-15 · lab-04 · Optimizacija Dockerfile-a

- **Alat:** Claude - Haiku 5.5
- **Za što:** Optimiziraj naivni `Dockerfile`.

```Dockerfile
# ------------------------------ Naive ------------------------------ #

FROM python:3.12
WORKDIR /app
COPY . .
RUN pip install -r requirements.txt
CMD ["uvicorn", "main:app", "--host", "0.0.0.0", "--port", "8000"]
```

**Image build-time**: `52s`

**Image size**: `~1.2GB`

**whoami:** `root`

&nbsp;

```Dockerfile
# ------------------------------ AI optimized ------------------------------ #

# Koristi specifičnu, manju i redovito ažuriranu sliku
FROM python:3.12-slim

# Ne pokreći aplikaciju kao root
RUN groupadd --system app && useradd --system --gid app --home /app app

WORKDIR /app

# Sprječava pisanje .pyc datoteka i osigurava da logovi odmah izlaze
ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1 \
    PIP_NO_CACHE_DIR=1 \
    PIP_DISABLE_PIP_VERSION_CHECK=1

# Instaliraj ovisnosti prije kopiranja koda (bolje keširanje slojeva)
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Kopiraj samo potreban kod
COPY --chown=app:app . .

USER app

EXPOSE 8000

CMD ["uvicorn", "main:app", "--host", "0.0.0.0", "--port", "8000"]
```

**Image build-time**: `18s`

**Image size**: `~203MB`

**whoami:** `app`

&nbsp;

AI optimizirani `Dockerfile` koristi slim-base, postavlja non-root korisnika i ovisnosti prije koda sprema u cache -> ali nije multi-stage. Pošto ima samo jedan `FROM`, sve se sprema u finalnome `image`-u, a za multi-stage treba prvo instalirati `requirements` u prvoj fazi pa ih kopirati u drugu.

U finalnome `Dockerfile`-u sam napravio više prema primjeru sa [Merlina](https://moodle.srce.hr/2026-2027/pluginfile.php/13520465/mod_resource/content/1/04_Kontejneri_1.pdf), sa par promjena:

- `WORKDIR /app` -> postavljamo radni direktorij,
- `EXPOSE 8000` -> dokumentacijska naredba, govori Docker-u i čitatelju da aplikacija unutar container-a sluša na `8000`,
- `HEALTHCHECK ... || exit 1` -> ako `HEALTHCHECK CMD` vrati grešku, izvršava se naredba `exit 1`, što će označiti container kao `unhealthy`.

&nbsp;

```Dockerfile
# ------------------------------ Final ------------------------------ #

# Faza 1: instalacija ovisnosti
FROM python:3.12-slim AS builder
COPY requirements.txt .
RUN pip install --no-cache-dir --prefix=/install -r requirements.txt

# Faza 2: runitme
FROM python:3.12-slim
RUN useradd --create-home --uid 10001 app
COPY --from=builder /install /usr/local
WORKDIR /app
COPY . .
USER app
EXPOSE 8000
HEALTHCHECK CMD python -c "import urllib.request; urllib.request.urlopen('http://localhost:8000/health', timeout=2)" || exit 1
CMD ["uvicorn", "main:app", "--host", "0.0.0.0", "--port", "8000"]
```

**Image build-time**: `17s`

**Image size**: `~203MB`

**whoami:** `app`

---

&nbsp;

&nbsp;

---

### 2026-11-22 · lab-05 · `/dev/null`

- **Alat:** Claude - Haiku 5.5
- **Za što:** Što je datoteka `/dev/null`?
- **Što sam naučio:** `/dev/null` je posebna datoteka u Linux/Unix sustavima koja automatski briše sve što se u nju zapiše.
- **Što sam provjerio / ispravio:** Provjerio ako `>/dev/null 2>&1` i `>/dev/null 2>/dev/null` daje isti rezultat, odnosno ako se output šalje na isto mjesto.

---

### 2026-11-22 · lab-05 · `context:` unutar `compose.yaml`

- **Alat:** Claude - Haiku 5.5
- **Za što:** Unutar `compose.yaml`, čemu služi `context:` unutar `build:` bloka?
- **Što sam naučio:** `context` je mapa koja se šalje Docker daemonu pri build-u slike, unutar koje se može kopirati samo datoteke iz te mape.
- **Što sam provjerio / ispravio:** Provjerio da li se može ovaj dio kraće napisati, ali da funkcionalnost se ne promijeni. Saznao da se može napisati kao `build: ./app` -> funkcionalnost ostaje praktički ista. 

---

&nbsp;

&nbsp;

---

### 2026-12-01 · lab-06 · Preskakanje servisa u CI-u

- **Alat:** Claude - Haiku 5.5
- **Za što:** Kako preskočiti servise u `ci.yml` s obzirom da nisam koristio `conftest.py`?
- **Što je predložio:** Ukloniti `services` u `test` job-u i `env` dio unutar `Test` step-a u `ci.yml` te `--deselect` funkcije `test_health_returns_ok` unutar `test_health.py` pri `run`-u.
- **Što sam provjerio / ispravio:** Pri namjernom rušenju `health`-a radi testiranja `ci`-a (`demo-red-ci`), pokušao sam `--ignore` na cijelu datoteku (radi preskakanja dijela koji testira `health` servisa), ali to je isključilo sve testove, uključujući onog kojeg smo modificirali u `test_health.py` - rezultat toga je bio da CI javlja `no tests ran`.
- **Što sam naučio:** `--ignore` isključuje cijelu datoteku, dok `--deselect` samo jedan konkretan test. AKo se preskoče svi testovi, `pytest` javlja `no tests ran`.

---

&nbsp;

&nbsp;

--- 

### 2026-12-07 · lab-07 · `images: ghcr.io/${{ github.repository }}`

- **Alat:** Claude - Haiku 5.5
- **Za što:** Što je i čemu služo `images:` u koraku `docker/metadata-action` ?
- **Što je predložio:** Postaviti `images: ghcr.io/${{ github.repository }}`, pa će metadata-action generirati pune tagove za tu sliku.
- **Što sam naučio:** `images` govori akciji ime slike u registru na koje se primjenjuju tagovi (`sha`, `latest`) i labele koje ona generira.

---

### 2026-12-07 · lab-07 · `tags` i `labels` iz `steps.meta.outputs`

- **Alat:** Claude - Haiku 5.5
- **Za što:** Kako u koraku `Build and Push` proslijediti tagove i labele koje je generirao `metadata-action`?
- **Što je predložio:** `tags: ${{ steps.meta.outputs.tags }}` i `labels: ${{ steps.meta.outputs.labels }}`, s `id: meta` na koraku metadata.
- **Što sam provjerio / ispravio:** `tags` je bio pogrešno napisan dva puta - ispravljeno. 
- **Što sam naučio:** `steps.<id>.outputs.<tags/labels>` čita izlaz prethodnog koraka. `tags` je popis tagova, a `labels` su labele slike. Referencira se preko `id: meta` na koraku `Image tags`.

---

### 2026-12-07 · lab-07 · `ARG` i `ENV` za `APP_VERSION` u Dockerfileu

- **Alat:** Claude - Haiku 5.5
- **Za što:** Kako verzija (`sha`) iz `build-args` dolazi do aplikacije u Docker imageu?
- **Što je predložio:** Dodati `ARG APP_VERSION=dev` prije `ENV APP_VERSION=${APP_VERSION}` u runtime fazi.
- **Što sam naučio:** `ARG` postoji samo tijekom builda i dobiva vrijednost iz `--build-arg`, a `ENV` ostaje u slici i kontejneru - zato se `ARG` povezuje s `ENV`. `ARG` iz jedne faze ne prelazi u drugu sam po sebi, pa ga treba ponoviti u runtime fazi.

---

### 2026-12-07 · lab-07 / ci-publish-fix · `CI` Publish job ne može pronaći Dockerfile

- **Alat:** Claude - Haiku 5.5
- **Za što:** Kako da `publish` job pronađe Dockerfile bez premještanja u root?
- **Što je predložio:** Dodati `context: ./app`, `file: ./app/Dockerfile` i `checkout` action u `Build and Push`.
- **Što sam naučio:** `checkout` preuzme repo na runner, a `context` je mapa koju Docker šalje na build - relativna na korijen repoa. `file` je putanja do Dockerfilea i može biti različita od konteksta.
---

&nbsp;

&nbsp;

--- 

### 2026-12-14 · lab-08 · Uklanjanje zadanog `nginx` site-a

- **Alat:** Claude - Haiku 5.5
- **Za što:** Kako riješiti `duplicate default server for 0.0.0.0:80` u `nginx -t`?
- **Što je predložio:** Obrisati `/etc/nginx/sites-enabled/default` taskom `file` sa `state: absent`, uz `notify` na handler za reload.
- **Što sam provjerio / ispravio:** Problem je bio default-ni `nginx` site - sukobljavao se sa mojom stranicom. Provjerio sam `sudo nginx -t` preko SSH-a, vraća `test is successful`.
- **Što sam naučio:** `nginx` dopušta samo jedan `default_server` po adresi i portu.

---

### 2026-12-14 · lab-08 · Omogućavanje site-a (sites-enabled)

- **Alat:** Claude - Haiku 5.5
- **Za što:** Zašto se konfiguracija site-a ne piše direktno u `sites-enabled/`, nego u `sites-available/` pa se povezuje simboličkom vezom?
- **Što je predložio:** Predložak zapisati u `sites-available/`, a taskom `file` sa `state: link` napraviti simboličku vezu u `sites-enabled/`.
- **Što sam naučio:** `sites-available/` je spremište konfiguracija, a `sites-enabled/` sadrži samo aktivne. Simbolička veza je samo pokazivač, a ne hard copy - zato promjena u izvoru vrijedi i za aktivni site.

---

### 2026-12-14 · lab-08 · `mode: "0644"`

- **Alat:** Claude - Haiku 5.5
- **Za što:** Što znači `mode: "0644"` i zašto je zapisan u navodnicima?
- **Što sam naučio:** `0644` je oktalni zapis dozvola - vlasnik čita i piše (`rw-`), grupa i ostali samo čitaju (`r--`) -> mora biti u navodnicima jer bi inače YAML mogao shvatiti da je to normalni broj i maknuti vodeću nulu.

---