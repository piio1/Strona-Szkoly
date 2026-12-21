import csv
from pathlib import Path

from flask import Flask, redirect, render_template, request, url_for


app = Flask(__name__)
CSV_PATH = Path(__file__).with_name('nauczyciele.csv')

@app.route('/')
def home():
    return render_template('home.html')

@app.route('/szukaj')
def szukaj():
    query = request.args.get('q', '').strip().lower()
    results = []

    if query:
        pages = [
            {'title': 'Strona główna', 'text': 'Aktualności, wydarzenia i szybkie linki', 'url': url_for('home')},
            {'title': 'Informacje o szkole', 'text': 'Adres, organizacja, kontakt i baza informacji', 'url': url_for('informacje')},
            {'title': 'Nauczyciele', 'text': 'Lista nauczycieli i przedmiotów', 'url': url_for('nauczyciele')},
            {'title': 'Dodawanie nauczycieli', 'text': 'Formularz dodawania nauczyciela', 'url': url_for('form')},
        ]
        results = [page for page in pages if query in (page['title'] + ' ' + page['text']).lower()]

    return render_template('szukaj.html', query=query, results=results)

@app.route('/informacje')
def informacje():
    return render_template('informacje.html')

@app.route('/nauczyciele')
def nauczyciele():
    nauczyciele = []

    if CSV_PATH.exists():
        with CSV_PATH.open('r', encoding='utf-8', newline='') as file:
            reader = csv.reader(file)
            rows = list(reader)

        if rows:
            if rows[0] == ['Imię', 'Nazwisko', 'Przedmiot']:
                rows = rows[1:] 
            nauczyciele = [row for row in rows if len(row) == 3]

    return render_template('nauczyciele.html', nauczyciele=nauczyciele)

@app.route('/dodawanie-nauczycieli', methods=['GET', 'POST'])
@app.route('/dodawanie_nauczycieli', methods=['GET', 'POST'])
def form():
    if request.method == 'POST':
        imie = request.form.get('imie', '').strip()
        nazwisko = request.form.get('nazwisko', '').strip()
        przedmiot = request.form.get('przedmiot', '').strip()

        if imie and nazwisko and przedmiot:
            with CSV_PATH.open('a', encoding='utf-8', newline='') as file:
                writer = csv.writer(file)
                if CSV_PATH.stat().st_size == 0:
                    writer.writerow(['Imię', 'Nazwisko', 'Przedmiot'])
                writer.writerow([imie, nazwisko, przedmiot])

        return redirect(url_for('nauczyciele'))
    return render_template('dodawanie_nauczycieli.html')


if __name__ == '__main__':
    app.run(debug=True)