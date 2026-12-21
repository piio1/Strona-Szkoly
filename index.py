import csv
from pathlib import Path

from flask import Flask, jsonify, redirect, render_template, request, url_for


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

@app.route('/api/asystent', methods=['POST'])
def asystent():
    data = request.get_json(silent=True) or {}
    pytanie = str(data.get('message', '')).strip().lower()

    if not pytanie:
        return jsonify({'reply': 'Napisz pytanie, a spróbuję Ci pomóc.'})

    if any(word in pytanie for word in ('nauczyciel', 'nauczyciele', 'przedmiot')):
        return jsonify({'reply': 'Listę nauczycieli i przedmiotów znajdziesz w zakładce „Nauczyciele”. Możesz też przejść bezpośrednio: ' + url_for('nauczyciele')})

    if any(word in pytanie for word in ('adres', 'gdzie', 'kontakt', 'telefon', 'email')):
        return jsonify({'reply': 'Aktualne dane kontaktowe i adres znajdują się na stronie „Informacje”.'})

    if any(word in pytanie for word in ('godzin', 'lekcj', 'plan', 'dzwonek')):
        return jsonify({'reply': 'Informacje o planach lekcji i godzinach zajęć sprawdź u sekretariatu lub w zakładce „Informacje”.'})

    if any(word in pytanie for word in ('rekrut', 'kandydat', 'dokument')):
        return jsonify({'reply': 'W sprawie rekrutacji i wymaganych dokumentów skontaktuj się z sekretariatem szkoły.'})

    if any(word in pytanie for word in ('nazwa szkoły', 'nazwa szkoly', 'nazywa szkoła', 'nazywa szkola', 'nazywa', 'jaka to szkoła', 'jaka to szkola', 'zespół szkół', 'zespol szkol', 'kopernik', 'kopernika', 'bełżyc', 'belzyc')):
        return jsonify({'reply': 'Ta szkoła to Zespół Szkół im. Mikołaja Kopernika w Bełżycach.'})

    if any(word in pytanie for word in ('dzień dobry', 'cześć', 'czesc', 'hej')):
        return jsonify({'reply': 'Dzień dobry! Pomogę Ci znaleźć informacje o Zespole Szkół im. Mikołaja Kopernika w Bełżycach.'})

    return jsonify({'reply': 'Nie jestem pewny odpowiedzi. Spróbuj pytania o nauczycieli, adres, zajęcia, plan lekcji lub rekrutację.'})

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