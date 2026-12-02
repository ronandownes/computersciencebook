"""Local, fictional, read-only database website for learning.

Run: python examples/equipment_website.py
Open http://127.0.0.1:8000 and stop with Ctrl+C.
It uses no personal records and is not a production web server.
"""
from html import escape
from http.server import BaseHTTPRequestHandler, HTTPServer
from pathlib import Path
from urllib.parse import parse_qs, urlsplit
import sqlite3

DATABASE = Path(__file__).with_name('equipment-demo.sqlite3')

def initialise(path=DATABASE):
    with sqlite3.connect(path) as db:
        db.execute('PRAGMA foreign_keys = ON')
        db.executescript('''
        CREATE TABLE IF NOT EXISTS categories(
          category_id INTEGER PRIMARY KEY, label TEXT NOT NULL UNIQUE);
        CREATE TABLE IF NOT EXISTS items(
          item_id INTEGER PRIMARY KEY, name TEXT NOT NULL,
          category_id INTEGER NOT NULL REFERENCES categories(category_id),
          price_cents INTEGER NOT NULL CHECK(price_cents >= 0),
          mass_kg REAL NOT NULL CHECK(mass_kg >= 0));
        ''')
        db.executemany('INSERT OR IGNORE INTO categories VALUES (?, ?)',
                       [(1, 'Media'), (2, 'Sport')])
        db.executemany('INSERT OR IGNORE INTO items VALUES (?, ?, ?, ?, ?)',
                       [(1, 'Camera', 1, 500, 0.6),
                        (2, 'Tripod', 1, 200, 1.4),
                        (3, 'Ball', 2, 100, 0.4)])

def records(category='', path=DATABASE):
    with sqlite3.connect(path) as db:
        return db.execute('''
        SELECT items.name, categories.label, items.price_cents
        FROM items JOIN categories USING(category_id)
        WHERE (? = '' OR categories.label = ?)
        ORDER BY items.name
        ''', (category, category)).fetchall()

def page(category='', path=DATABASE):
    rows = ''.join(
        '<tr><td>' + escape(name) + '</td><td>' + escape(label) +
        f'</td><td>€{cents / 100:.2f}</td></tr>'
        for name, label, cents in records(category, path))
    options = ''.join(
        '<option value="' + value + '"' +
        (' selected' if category == value else '') + '>' +
        (value or 'All categories') + '</option>'
        for value in ('', 'Media', 'Sport'))
    return '''<!doctype html><html lang="en"><meta charset="utf-8">
    <meta name="viewport" content="width=device-width,initial-scale=1">
    <title>Club equipment</title>
    <style>body{font:18px/1.6 system-ui;max-width:45rem;margin:2rem auto;padding:1rem}
    td,th{padding:.5rem 1rem;text-align:left}select,button{font:inherit}</style>
    <main><h1>Club equipment</h1><p>Fictional daily hire prices.</p>
    <form><label for="category">Category</label>
    <select name="category" id="category">''' + options + '''</select>
    <button>Show items</button></form>
    <table><caption>Matching items</caption><thead><tr>
    <th scope="col">Item</th><th scope="col">Category</th>
    <th scope="col">Daily price</th></tr></thead><tbody>''' + rows + '''
    </tbody></table><p>''' + str(len(records(category, path))) + ''' items found.</p>
    </main></html>'''

class Handler(BaseHTTPRequestHandler):
    def do_GET(self):
        parsed = urlsplit(self.path)
        if parsed.path != '/':
            self.send_error(404); return
        category = parse_qs(parsed.query).get('category', [''])[0]
        data = page(category).encode('utf-8')
        self.send_response(200)
        self.send_header('Content-Type', 'text/html; charset=utf-8')
        self.send_header('Content-Length', str(len(data)))
        self.end_headers(); self.wfile.write(data)

if __name__ == '__main__':
    initialise()
    print('Open http://127.0.0.1:8000 — Ctrl+C stops the local example.')
    with HTTPServer(('127.0.0.1', 8000), Handler) as server:
        try:
            server.serve_forever()
        except KeyboardInterrupt:
            print('\nStopped.')
