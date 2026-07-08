# Adil Faisal — Portfolio

## Structure
```
portfolio/
  backend/       Flask app — serves the site + handles the contact form
    app.py
    requirements.txt
  frontend/      HTML/CSS/JS — the actual site
    index.html
    style.css
    script.js
```

## Run it locally
```bash
cd backend
pip install -r requirements.txt
python app.py
```
Then open **http://localhost:5000** in your browser.

## What happens when someone submits the contact form
1. The frontend (`script.js`) sends the name/email/message to `POST /api/contact`.
2. The backend (`app.py`) validates it (checks it's not empty, checks the email looks real).
3. If valid, it's saved into `backend/messages.db` — a SQLite file that gets created automatically the first time you run the app.
4. You can check what's landed in it anytime by visiting **http://localhost:5000/api/messages** while the server is running.

## Editing content
All the actual text (projects, bio, etc.) lives in `frontend/index.html` — just edit it directly, no build step needed.

## Next steps if you want to go further
- Right now messages just sit in the database — hook up an email service (e.g. SendGrid, or Python's `smtplib`) inside `app.py` if you want an email notification each time someone submits.
- To put this online, you'd deploy the backend somewhere like Render or Railway (free tiers exist) — happy to walk through that when you're ready.
