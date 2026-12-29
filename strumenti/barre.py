# -*- coding: utf-8 -*-
"""Barre di sezione: nome della sezione + le sue pagine, sotto l'intestazione.
Le definizioni stanno qui e sono usate sia da questo inseritore (pagine
scritte a mano) sia da genera.py (pagine generate)."""

SEZIONI = {
 'istituto': ("L'Istituto", [
    ('Chi siamo', 'istituto.html'),
    ('La cultura di Sophia', 'cultura.html'),
    ('Il campus', 'campus.html'),
    ('Docenti', 'docenti.html'),
    ('Staff e organi', 'staff.html'),
 ]),
 'studiare': ("Studiare", [
    ('Studiare a Sophia', 'studiare.html'),
    ('I corsi', 'offerta.html'),
    ('Dottorato', 'dottorato.html'),
    ('Ammissione', 'ammissione.html'),
    ('Rette e residenze', 'studiare.html#rette'),
    ('Insegnamenti', 'corsi/index.html'),
 ]),
 'ricerca': ("Ricerca", [
    ('Centri', 'ricerca.html#centri'),
    ('Temi', 'ricerca.html#linee'),
    ('Pubblicazioni', 'ricerca.html#pubblicazioni'),
 ]),
 'dialogo': ("Dialogo", [
    ('Cattedre', 'dialogo.html#cattedre-tematiche'),
    ('Incontri pubblici', 'dialogo.html#cattedre-sophia'),
    ('Per insegnanti', 'dialogo.html#formazione'),
    ('Web Academy', 'dialogo.html#webacademy'),
 ]),
}

def barra(chiave, corrente='', su=''):
    titolo, voci = SEZIONI[chiave]
    pezzi = []
    for testo, url in voci:
        attivo = ' aria-current="page"' if url == corrente else ''
        pezzi.append('<a href="%s%s"%s>%s</a>' % (su, url, attivo, testo))
    return ('<nav class="sez-nav" aria-label="Sezione %s">\n  <div class="wrap">\n'
            '    <span class="sez-titolo">%s</span>\n'
            '    <div class="sez-voci">%s</div>\n  </div>\n</nav>'
            % (titolo, titolo, ''.join(pezzi)))
