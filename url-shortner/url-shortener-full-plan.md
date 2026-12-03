# From Scratch — Project 01: URL Shortener

**Repo:** `Sri-Karthikeya/from-scratch`
**Rule of this whole repo:** 0% AI-written code. Every line is typed by hand,
after reading official docs. AI is allowed only to explain an error message
or review code *after* it's already written — never to generate the first
draft.

---

## 1. What this project is

A URL shortener — the kind of app that takes a long link and gives you back
something like `short.ly/ab12Xy`, and redirects people who visit it back to
the original link.

It's a small idea, but building it properly touches almost everything a real
backend + frontend job needs:

- A backend API (Flask)
- A real database, raw SQL (SQLite)
- Real authentication (signup/login, password hashing, sessions)
- A frontend that talks to that backend (HTML/CSS/JS, fetch)
- Actual UI/UX decisions, not just "make it look okay"
- Deployment, like a real shipped product

**Why build it this way instead of just building it end to end in one go:**
if you jump straight to the full app, you'll hit five unfamiliar concepts
at once (routing, SQL, hashing, JWTs, fetch, styling) and end up leaning on
AI to get unstuck, which defeats the point. Instead, each concept gets its
own tiny standalone project first — called a **module** — so you learn it
in isolation, cleanly, then bring all of them together into the real thing.

---

## 2. Git & GitHub workflow (do this from day one)

- [ ] Create the folder structure below **inside your existing `from-scratch` repo** — don't make a new repo per project.
- [ ] `git add` + `git commit` after **every module**, not just at the end. Small, frequent commits — this becomes your own proof-of-work log.
- [ ] Write real commit messages: `"Module 01: Flask routing + Jinja templates working"` not `"update"` or `"fix"`.
- [ ] Push to GitHub after every module is finished and explained — don't let work sit only on your machine.
- [ ] Each module folder gets its own short `README.md`: what it does, what you learned, what you'd do differently. This is what makes the repo actually valuable to look back on (or show someone) later — not just code, but a record of learning.
- [ ] `.gitignore` — make sure `venv/`, `__pycache__/`, `.env`, and `*.db` (if you don't want to commit local DB files) are excluded. Learn what a `.gitignore` does if you don't already — don't just copy one blindly.
- [ ] Never commit secrets (JWT secret key, etc.) — use a `.env` file, and add `.env` to `.gitignore`.

---

## 3. Repo structure

```
from-scratch/
  README.md                  ← top-level repo readme (already exists)
  LICENSE
  .gitignore

  url-shortener/
    README.md                 ← what this project is, link to modules + final

    learning/
      01-flask-basics/
        README.md
        app.py
        templates/
      02-sqlite-crud/
        README.md
        notes_cli.py
        app.py
      03-auth-mini/
        README.md
        app.py
        database.py
        templates/
        static/
      04-fetch-frontend/
        README.md
        index.html
        static/js/
      05-ui-styling/
        README.md
        (restyled version of module 03 or 04)

    final/
      README.md
      app.py
      database.py
      templates/
      static/
        css/
        js/
```

Each `learning/0X-*` folder is a small, standalone, throwaway project — just
to learn that one concept cold, committed to git on its own. Once all
modules are done and you can explain them, `final/` is the real
url-shortener, built using what you now actually know.

---

## 4. Modules (build these in order)

### Module 01 — Flask Basics

**Goal:** get comfortable with routing, requests, responses, templates —
before any DB or auth complexity.

**Docs first:**
- Flask Quickstart — https://flask.palletsprojects.com/en/latest/quickstart/
- MDN HTTP overview — https://developer.mozilla.org/en-US/docs/Web/HTTP/Overview
- MDN status codes — https://developer.mozilla.org/en-US/docs/Web/HTTP/Status

**Build:** a tiny "Quote of the Day" Flask app
- [ ] `GET /` — renders an HTML page with a random quote from a hardcoded Python list
- [ ] `GET /quote` — same thing but returns JSON instead of HTML
- [ ] `GET /quote/<id>` — returns a specific quote by index, 404 if out of range
- [ ] `POST /quote` — accepts JSON `{ "text": "..." }`, appends to the in-memory list, returns 201
- [ ] Use Jinja templating for the HTML route (not raw strings)

**Must explain:** HTML vs JSON response, how Flask maps URL patterns to functions, what `<id>` in a route does, why POST returns 201 not 200.

**Commit:** `Module 01: Flask routing + Jinja templates working`

---

### Module 02 — SQLite CRUD

**Goal:** raw SQL comfort — create, read, update, delete — no ORM, no web layer at first.

**Docs first:**
- Python `sqlite3` docs — https://docs.python.org/3/library/sqlite3.html
- SQLBolt (do the exercises) — https://sqlbolt.com/ — lessons 1–13 minimum

**Build:** a CLI + Flask "Notes app"
- [ ] Write a standalone script that dynamically creates a `notes` table with `CREATE TABLE IF NOT EXISTS` — decide the schema yourself (id, title, content, created_at)
- [ ] Build and test the CLI functions first: add/list/update/delete a note, calling them directly in a Python shell
- [ ] Then wrap the functions in Flask routes: `POST /notes`, `GET /notes`, `GET /notes/<id>`, `PUT /notes/<id>`, `DELETE /notes/<id>` — full CRUD over HTTP
- [ ] Handle: note not found (404), missing fields (400)

**Must explain:** why `IF NOT EXISTS`, script-connects-once vs server-connects-per-request, what SQL injection is and how `?` placeholders prevent it, which HTTP verb maps to which SQL operation.

**Commit:** `Module 02: SQLite CRUD, CLI + Flask routes`

---

### Module 03 — Auth Mini Project (cool UI + backend)

**Goal:** the one skill you specifically said you can't write yet — isolate it fully, with a real login page.

**Docs first:**
- OWASP Authentication Cheat Sheet — https://cheatsheetseries.owasp.org/cheatsheets/Authentication_Cheat_Sheet.html
- jwt.io intro — https://jwt.io/introduction
- `bcrypt` docs — https://pypi.org/project/bcrypt/
- `PyJWT` docs — https://pypi.org/project/PyJWT/
- MDN Fetch API — https://developer.mozilla.org/en-US/docs/Web/API/Fetch_API/Using_Fetch

**Build:** a standalone "Auth Playground" — signup/login/protected page, styled properly
- [ ] Backend: `users` table with bcrypt-hashed passwords, `POST /signup`, `POST /login` issuing a JWT, and a protected `GET /me` route that returns user info only when the JWT is valid
- [ ] Frontend: make a genuinely nice-looking login/signup page; spend real time on it as UI practice. Include:
  - Toggle between Login / Signup
  - Client-side validation feedback (empty fields, password too short, etc.)
  - Loading state on submit
  - Error messages shown from the backend (wrong password, email taken)
  - On success, redirect to a simple "Welcome, `<email>`" protected page, fetched via `GET /me` using the stored JWT
- [ ] Logout clears the token and redirects back to login

**Must explain:** bcrypt vs plain hashing, JWT structure and tampering, where you stored the token and the tradeoff, why the protected page re-validates via the backend instead of trusting the frontend alone, and what 401 vs 403 means and where you used each.

**Commit:** `Module 03: Auth playground — signup/login/JWT working`

---

### Module 04 — Fetch + Frontend Wiring

**Goal:** vanilla JS talking to a backend — async, error handling, dynamic rendering — separate from auth complexity.

**Docs first:**
- MDN Fetch API (focus on error handling this time) — https://developer.mozilla.org/en-US/docs/Web/API/Fetch_API/Using_Fetch
- MDN forms in JS — https://developer.mozilla.org/en-US/docs/Learn_web_development/Extensions/Forms

**Build:** a small "GitHub user lookup" tool (use a public API, or reuse Module 02's Notes API; no backend is needed for the public API option)
- [ ] Add an input box; on submit, use `fetch()` to call the GitHub public API (or your Notes API) and render results dynamically into the DOM
- [ ] Handle the loading state (spinner/text while fetching)
- [ ] Handle errors (invalid username / network failure) with a real message, not a silent `console.log`
- [ ] Empty state
- [ ] No page reloads — everything happens via JavaScript updating the DOM

**Must explain:** what `async/await` is doing, the difference between a network-level fetch failure and a non-2xx response, and why loading/error/empty states matter in every UI you build.

**Commit:** `Module 04: Fetch-based frontend with loading/error/empty states`

---

### Module 05 — UI Styling Pass

**Goal:** deliberate UI/UX practice — make something functional look intentional.

**Docs first:**
- Laws of UX — https://lawsofux.com/ (skim Fitts's Law, Hick's Law, Jakob's Law)
- Search "Refactoring UI tips" (Adam Wathan & Steve Schoger) — read a summary on spacing, hierarchy, contrast, one accent color

**Build:** restyle Module 03's Auth Playground (or Module 04's tool) properly
- [ ] Wireframe first (paper or Excalidraw) — sketch the layout before touching CSS or choosing colors
- [ ] Pick one consistent spacing scale (4/8px multiples) and use it everywhere
- [ ] Establish clear typographic hierarchy for heading/body/label/button sizes and weights
- [ ] Use one accent color; keep everything else neutral/grey
- [ ] Give every interactive element obvious hover/active/disabled states
- [ ] Make it responsive and test at mobile width, not just desktop

**Must explain:** why consistent spacing matters more than picking nice individual numbers, what visual hierarchy means and how you created it, and one specific UX law you applied and where.

**Commit:** `Module 05: UI/UX styling pass applied`

---

## 5. Final Project — Assemble url-shortener

Once all 5 modules are done, committed, and you can answer their "must
explain" sections without hesitating — build `final/`: the real
url-shortener, combining everything.

**What final/ pulls from each module:**
- Flask routing + templates → Module 01
- SQLite schema + CRUD, now for `users` and `urls` → Module 02
- Full auth flow (bcrypt + JWT, protected routes) → Module 03
- Frontend dashboard with fetch + loading/error/empty states → Module 04
- Wireframed, properly styled UI → Module 05
- **New logic, specific to this project:** base62 short-code generation, collision handling, redirect (302) logic, click count tracking

**Build order:**
1. DB schema (`users`, `urls`) — design yourself, referencing Module 02
2. Signup/login/protected routes — rebuild using your Module 03 understanding (don't copy-paste the module code)
3. `POST /shorten` — new: base62 code generation + collision handling
4. `GET /<code>` — redirect + click count increment
5. `GET /my-links` — return user's links as JSON
6. Frontend: signup/login page, dashboard (create-link form + link list), using Module 04 patterns
7. Styling pass using Module 05's approach
8. Deploy — Render / Railway / Fly.io, secrets via environment variables

**Final "must explain" list (combines everything):**
1. Why bcrypt over plain hashing?
2. JWT structure — what happens if the payload is tampered with?
3. Why these specific fields in `users`/`urls` — what breaks if one's removed?
4. Short code collision — how did you handle two generated at once?
5. Why GET + 302 for the redirect route?
6. Index vs primary key — where used?
7. Why a vague login error message?
8. Where's the JWT stored on the frontend, and what's the tradeoff?
9. How does the UI handle backend being slow/down?
10. Why this layout hierarchy on the dashboard?

**Commit:** `Final: url-shortener complete — auth, CRUD, shortening, styled UI, deployed`

---

## 6. Rules across everything

- Read only the docs listed for the module you're currently on — not everything upfront.
- Write the first version of every piece yourself. AI reviews *after*, never generates first.
- Type code, don't paste it.
- Test backend with curl/Postman before wiring up any frontend, in every module.
- Commit after each module — small, frequent, real messages.
- After each module, say the "must explain" answers out loud (or write them in that module's README) before moving on.
- Each module folder gets a short README — what it does, what you learned, what was hard.
- Keep each learning module standalone; don't try to make its code reusable in the final project. The goal is understanding. Rewrite the ideas in `final/` so the work consolidates what you learned.
