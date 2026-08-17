# url-shortener — Learning Modules (build these before the final project)

## Folder structure

```
from-scratch-labs/
  url-shortener/
    learning/
      01-flask-basics/
      02-sqlite-crud/
      03-auth-mini/
      04-fetch-frontend/
      05-ui-styling/
    final/
      app.py
      database.py
      templates/
      static/
```

Each `learning/0X-*` folder is a **small, standalone, throwaway project** —
just to learn that one concept cold. Once you've built all 5 and can explain
them, you build `final/` — the real url-shortener — using what you now
actually know, not what you copied.

**Rule stays the same everywhere:** write first, docs before AI, AI only to
review/debug after a real attempt.

---

## Module 01 — Flask Basics (mini project)

**Goal:** get comfortable with routing, requests, responses, templates —
before any DB or auth complexity.

**Docs to read first:**
- Flask Quickstart: https://flask.palletsprojects.com/en/latest/quickstart/
- MDN HTTP overview: https://developer.mozilla.org/en-US/docs/Web/HTTP/Overview
- MDN status codes: https://developer.mozilla.org/en-US/docs/Web/HTTP/Status

**Build:** a tiny "Quote of the Day" Flask app
- [ ] `GET /` — renders an HTML page with a random quote from a hardcoded Python list
- [ ] `GET /quote` — same thing but returns JSON instead of HTML
- [ ] `GET /quote/<id>` — returns a specific quote by index, 404 if out of range
- [ ] `POST /quote` — accepts JSON `{ "text": "..." }`, appends to the in-memory list, returns 201
- [ ] Use Jinja templating for the HTML route (not just returning raw strings)

**You should be able to explain:** difference between returning HTML vs JSON from a route, how Flask maps URL patterns to functions, what `<id>` in a route path does, why POST should return 201 not 200.

---

## Module 02 — SQLite CRUD (mini project)

**Goal:** raw SQL comfort — create, read, update, delete — no ORM, no web layer yet (then add the web layer).

**Docs to read first:**
- Python `sqlite3` docs: https://docs.python.org/3/library/sqlite3.html
- SQLBolt lessons 1–13: https://sqlbolt.com/

**Build:** a CLI + Flask "Notes app"
- [ ] Write a standalone script that creates a `notes` table dynamically (`CREATE TABLE IF NOT EXISTS`) — decide the schema yourself (id, title, content, created_at)
- [ ] CLI version first: functions to add/list/update/delete a note, tested by calling them directly in a Python shell
- [ ] Then wrap in Flask routes: `POST /notes`, `GET /notes`, `GET /notes/<id>`, `PUT /notes/<id>`, `DELETE /notes/<id>` — full CRUD over HTTP
- [ ] Handle: note not found (404), missing fields in request (400)

**You should be able to explain:** why `CREATE TABLE IF NOT EXISTS`, difference between a script connecting to DB vs a web server doing it per-request, what SQL injection is and how parameterized queries (`?` placeholders) prevent it, what each CRUD HTTP verb maps to in SQL.

---

## Module 03 — Auth Mini Project (cool UI + backend)

**Goal:** this is the one you said you can't write yet — isolate it completely and nail it, with a real login page.

**Docs to read first:**
- OWASP Auth Cheat Sheet: https://cheatsheetseries.owasp.org/cheatsheets/Authentication_Cheat_Sheet.html
- jwt.io intro: https://jwt.io/introduction
- `bcrypt` docs: https://pypi.org/project/bcrypt/
- `PyJWT` docs: https://pypi.org/project/PyJWT/
- MDN Fetch API: https://developer.mozilla.org/en-US/docs/Web/API/Fetch_API/Using_Fetch

**Build:** a standalone "Auth Playground" — signup/login/protected page, styled properly
- [ ] Backend: `users` table (bcrypt-hashed passwords), `POST /signup`, `POST /login` issuing JWT, a `GET /me` protected route that returns user info only with valid JWT
- [ ] Frontend: a genuinely nice-looking login/signup page (this is your UI practice ground — spend real time on it) with:
  - Toggle between Login / Signup forms
  - Client-side validation feedback (empty fields, password too short, etc.)
  - Loading state on submit button
  - Error messages shown from backend (wrong password, email taken)
  - On success: redirect to a simple "Welcome, `<email>`" protected page, fetched via `GET /me` using the stored JWT
- [ ] Logout button that clears the token and redirects back to login

**You should be able to explain:** bcrypt vs plain hashing, JWT structure and tampering, where you stored the token and the tradeoff, why the protected page re-validates via the backend instead of trusting the frontend alone, what a 401 vs 403 means and where you used each.

---

## Module 04 — Fetch + Frontend Wiring (mini project)

**Goal:** get fully comfortable with vanilla JS talking to a backend — async, error handling, rendering dynamic data — separate from auth complexity.

**Docs to read first:**
- MDN Fetch API (revisit, focus on error handling this time): https://developer.mozilla.org/en-US/docs/Web/API/Fetch_API/Using_Fetch
- MDN working with forms in JS: https://developer.mozilla.org/en-US/docs/Learn_web_development/Extensions/Forms

**Build:** a small "GitHub user lookup" tool (uses a public API, no backend needed — or reuse Module 02's notes API)
- [ ] Input box → on submit, `fetch()` the GitHub public API (or your own Notes API from Module 02) and render results dynamically into the DOM
- [ ] Handle loading state (spinner/text while fetching)
- [ ] Handle error state (invalid username / network failure) — show a real message, not a silent console.log
- [ ] Handle empty state (no results)
- [ ] No page reloads — everything happens via JS updating the DOM

**You should be able to explain:** what `async/await` is actually doing, difference between a fetch that fails at the network level vs one that returns a non-2xx status, why you should always handle loading/error/empty states in any UI you build.

---

## Module 05 — UI Styling Pass (mini project)

**Goal:** deliberate UI/UX practice — take something already functional and make it look intentional, not accidental.

**Docs to read first:**
- Laws of UX: https://lawsofux.com/ (skim Fitts's Law, Hick's Law, Jakob's Law)
- Search "Refactoring UI tips" (Adam Wathan & Steve Schoger) — read a summary covering spacing, hierarchy, contrast, one accent color

**Build:** restyle Module 03's Auth Playground (or Module 04's tool) properly
- [ ] Wireframe first — sketch the layout on paper/Excalidraw before touching CSS
- [ ] Pick one consistent spacing scale (4/8px multiples) and stick to it everywhere
- [ ] Establish clear typographic hierarchy (heading/body/label/button font sizes+weights)
- [ ] One accent color, everything else neutral/grey
- [ ] Obvious hover/active/disabled states on every interactive element
- [ ] Make it responsive — test at mobile width, not just desktop

**You should be able to explain:** why consistent spacing matters more than "picking nice numbers," what visual hierarchy means and how you created it, one specific UX law you applied and where.

---

## Final Project — Assemble url-shortener

Once all 5 modules are done and you can answer their "explain" questions
without hesitating, build `final/` — the real thing, combining everything:

- Flask routing + templates (Module 01)
- SQLite schema + CRUD, now for `users` and `urls` tables (Module 02)
- Full auth flow, reused/adapted from Module 03 (bcrypt + JWT, protected routes)
- Frontend dashboard using fetch + loading/error/empty states (Module 04)
- A properly styled, wireframed UI (Module 05)
- New logic specific to url-shortener: base62 short code generation, collision handling, redirect (302) logic, click count tracking

**Build order for final/:**
1. DB schema (`users`, `urls`) — design yourself, referencing Module 02
2. Signup/login/protected routes — copy your understanding (not code) from Module 03
3. `POST /shorten` — new logic: base62 code generation + collision handling
4. `GET /<code>` — redirect + click count increment
5. `GET /my-links` — return user's links as JSON
6. Frontend: signup/login page, dashboard with create-link form + link list, using patterns from Module 04
7. Styling pass using Module 05's approach
8. Deploy (Render/Railway/Fly.io, env vars for secrets)

**Final "must explain" list** (combines everything):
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

---

## Rules across all modules
- Each module is standalone — don't worry about making them "reusable code" for the final project. The goal is understanding, not code reuse. You'll rewrite things in `final/`, and that rewrite is where the learning consolidates.
- Read only the docs listed for the module you're currently building — not everything upfront.
- Write first, AI reviews after.
- Type code, don't paste it.
- Test backend with curl/Postman before wiring any frontend, in every module.
- After each module, answer its "explain" questions out loud before moving to the next one.
