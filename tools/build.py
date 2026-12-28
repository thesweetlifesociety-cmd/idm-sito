#!/usr/bin/env python3
"""Genera le pagine del sito idm-to.it (statico).

Uso:  python3 tools/build.py      (scrive le pagine nella cartella del repo)

I contenuti ancora da ricevere sono segnati con la classe "avviso"
(riquadro tratteggiato oro): cercare 'avviso' prima della messa online.
"""
import os, time

OUT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
VER = time.strftime('%Y%m%d%H%M')

# ---------------------------------------------------------------- dati
EMAIL = 'idm@idm-to.it'
ANGELO = ('Angelo Salvioli', '+39 339 384 4458', '+393393844458')
VINCENZO = ('Vincenzo Orazio Pica', '+39 338 608 2787', '+393386082787')
WHATSAPP = 'https://chat.whatsapp.com/BFIzZJOwCZnEYe1JEfon4Q'
FACEBOOK = 'https://www.facebook.com/IstitutoDelleMotivazioniAPSETS'
YAPLA_SOCI = 'https://idm.s2.yapla.com/it/'
YAPLA_CORSI = None            # link Yapla ai corsi registrati: da ricevere
SEDE_LEGALE = None            # sede legale corretta: da ricevere
QUOTA = '50'

def avviso(testo):
    return f'<span class="avviso">{testo}</span>'

SEDE = SEDE_LEGALE or avviso('Sede legale da confermare')

def ext(href, testo, cls='link'):
    return f'<a class="{cls}" href="{href}" target="_blank" rel="noopener">{testo}</a>'

BTN_COMMUNITY = ext(WHATSAPP, 'Entra nella community', 'btn btn--pieno')

FONTS = ('<link rel="preconnect" href="https://fonts.googleapis.com">'
         '<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>'
         '<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Poppins:wght@300;400;500'
         '&family=Source+Serif+4:ital,opsz,wght@0,8..60,300;0,8..60,400;1,8..60,300;1,8..60,400&display=swap">')

NAV = [
    ('index.html', 'Home'),
    ('formazione.html', 'Formazione e consulenze'),
    ('chi-siamo.html', 'Chi siamo'),
    ('statuto.html', 'Il nostro statuto'),
    ('soci.html', 'Diventa socio'),
    ('risorse.html', 'Risorse gratuite'),
    ('collabora.html', 'Collabora con IdM'),
    ('contatti.html', 'Contatti'),
]

def header(current):
    links = ''.join(
        f'<a href="{h}"{" aria-current=\"page\"" if h == current else ""}>{t}</a>' for h, t in NAV)
    return f'''<header class="testata">
  <div class="wrap testata__in">
    <a class="testata__logo" href="index.html" aria-label="Istituto delle Motivazioni APS ETS, home"><img src="assets/logo-orizzontale-colore.svg" alt="Istituto delle Motivazioni APS ETS" width="130" height="41"></a>
    <button class="burger" type="button" aria-expanded="false" aria-controls="nav" id="burger">Menu</button>
    <nav class="nav" id="nav" aria-label="Principale">{links}<a class="nav__cta" href="{WHATSAPP}" target="_blank" rel="noopener">Entra nella community</a></nav>
  </div>
</header>'''

FOOTER = f'''<footer class="piede">
  <div class="wrap">
    <div class="piede__in">
      <div class="piede__logo">
        <img src="assets/logo-verticale-oro.svg" alt="Istituto delle Motivazioni APS ETS" width="87" height="80">
        <p style="max-width:34ch;font-size:.92rem">Associazione di Promozione Sociale impegnata nella formazione e nella crescita personale.</p>
      </div>
      <div>
        <h4>Istituto</h4>
        <ul><li><a href="formazione.html">Formazione e consulenze</a></li><li><a href="chi-siamo.html">Chi siamo</a></li><li><a href="statuto.html">Il nostro statuto</a></li><li><a href="soci.html">Diventa socio</a></li><li><a href="risorse.html">Risorse gratuite</a></li><li><a href="collabora.html">Collabora con IdM</a></li></ul>
      </div>
      <div>
        <h4>Contatti</h4>
        <ul>
          <li><span class="piede__ruolo">Info e segreteria</span>{ANGELO[0]}<br>{ANGELO[1]}</li>
          <li><span class="piede__ruolo">Assistenza tecnica</span>{VINCENZO[0]}<br>{VINCENZO[1]}</li>
          <li>{EMAIL}</li>
          <li><span class="piede__ruolo">Sede legale</span>{SEDE}</li>
        </ul>
      </div>
      <div>
        <h4>Canali</h4>
        <ul><li>{ext(WHATSAPP, 'Community WhatsApp', '')}</li><li>{ext(FACEBOOK, 'Facebook', '')}</li><li><a href="contatti.html#newsletter">Newsletter</a></li></ul>
      </div>
    </div>
    <div class="piede__legale">
      <span>Istituto delle Motivazioni APS ETS · Ente del Terzo Settore, D.Lgs. 117/2017 · Associazione apartitica e aconfessionale · C.F. 97875810018</span>
      <span>idm-to.it</span>
    </div>
  </div>
</footer>
<script>
(function(){{
  var b=document.getElementById('burger'),n=document.getElementById('nav');
  if(b&&n){{b.addEventListener('click',function(){{var o=n.classList.toggle('aperto');b.setAttribute('aria-expanded',o?'true':'false');}});}}
  document.querySelectorAll('form[data-newsletter]').forEach(function(f){{
    f.addEventListener('submit',function(e){{e.preventDefault();
      var ok=f.querySelector('.modulo__ok');var campi=f.querySelector('.modulo__campi');
      if(campi)campi.hidden=true; if(ok)ok.hidden=false;}});
  }});
  document.querySelectorAll('.copia').forEach(function(btn){{
    btn.addEventListener('click',function(){{
      var t=btn.getAttribute('data-copia');
      function sel(){{var el=btn.parentNode.previousElementSibling;if(el){{var r=document.createRange();r.selectNodeContents(el);var s=getSelection();s.removeAllRanges();s.addRange(r);}}}}
      if(navigator.clipboard&&navigator.clipboard.writeText){{navigator.clipboard.writeText(t).then(function(){{btn.textContent='Copiato';setTimeout(function(){{btn.textContent='Copia';}},1600);}},sel);}}else{{sel();}}
    }});
  }});
}})();
</script>'''

def hero_interna(occhiello, titolo, lead='', azioni=''):
    az = f'<div class="azioni" style="margin-top:8px">{azioni}</div>' if azioni else ''
    return f'''<section class="copertina hero hero--interna">
  <div class="hero__super" aria-hidden="true"><img src="assets/supergrafica-oro.svg" alt=""></div>
  <div class="hero__testo">
    <div class="hero__blocco">
      <span class="occhiello">{occhiello}</span>
      <h1 class="t-1">{titolo}</h1>
      {f'<p class="lead">{lead}</p>' if lead else ''}
      {az}
    </div>
  </div>
</section>'''

NEWSLETTER = f'''<form class="modulo" data-newsletter id="newsletter-form" novalidate>
  <div class="modulo__campi">
    <label for="nl-email">La tua email</label>
    <div class="modulo__riga">
      <input type="email" id="nl-email" name="email" placeholder="nome@esempio.it" autocomplete="email" required>
      <button class="btn btn--pieno" type="submit">Iscrivimi</button>
    </div>
    <p class="nota" style="margin-top:8px">Entra nella community e ricevi aggiornamenti sulle nostre attività.</p>
  </div>
  <p class="modulo__ok" hidden>Grazie. Ti terremo aggiornato sulle nostre attività.</p>
</form>'''

CANALI = f'''<div class="canali canali--4">
  <div class="canale"><h3>Community WhatsApp</h3><p>Avvisi su eventi e incontri, direttamente sul telefono.</p>{ext(WHATSAPP, 'Entra nella community')}</div>
  <div class="canale"><h3>Facebook</h3><p>Dirette, foto degli incontri e aggiornamenti sulle attività.</p>{ext(FACEBOOK, 'Segui la pagina')}</div>
  <div class="canale"><h3>Altri social</h3><p>Instagram, YouTube e gli altri canali dell'Istituto.</p>{avviso('Link in arrivo')}</div>
  <div class="canale"><h3>App IdM</h3><p>L'app dell'Istituto per restare sempre in contatto.</p>{avviso('Link in arrivo')}</div>
</div>'''

def quota_block(cta):
    return f'''<div class="quota quota--grande">
  <div class="quota__prezzo">
    <span class="occhiello">Quota annuale</span>
    <p class="quota__cifra"><span class="quota__euro">€</span>{QUOTA}</p>
    <p class="quota__nota">per anno sociale · si rinnova ogni anno</p>
    <div class="azioni">{cta}</div>
  </div>
  <div class="quota__lista">
    <span class="occhiello">Cosa comprende</span>
    <ul>
      <li>Accesso a corsi, seminari ed eventi riservati ai soci</li>
      <li>Una comunità attiva, dal vivo a Torino e online</li>
      <li>Aggiornamenti sulle attività dell'Istituto</li>
      <li><span>Partecipazione alla vita associativa, secondo lo <a href="statuto.html">statuto</a></span></li>
    </ul>
  </div>
</div>'''

def segreteria():
    return f'{ANGELO[0]} · {ANGELO[1]} · {EMAIL}'

# ---------------------------------------------------------------- HOME
def slot_evento():
    return f'''<article class="scheda">
        <div><span class="occhiello">In programmazione</span><h3 style="margin-top:12px">Titolo del corso o seminario</h3></div>
        <div><p>Breve descrizione dell'evento: a chi si rivolge e che cosa si porta a casa.</p>
        <div class="scheda__meta" style="margin-top:18px"><span><b>Quando</b>Da definire</span><span><b>Dove</b>Da definire</span></div></div>
        <div class="scheda__piede scheda__piede--info"><span class="occhiello">Segreteria e info</span><span>{ANGELO[0]} · {ANGELO[1]}</span></div>
      </article>'''

HOME = f'''<section class="copertina hero-centro">
  <div class="wrap hero-centro__in">
    <img class="hero-centro__logo" src="assets/logo-verticale-oro.svg" alt="Istituto delle Motivazioni APS ETS" width="260" height="239">
    <blockquote class="hero-centro__cit">
      <p class="cit">«Crescere e progredire significa cambiare.»</p>
      <cite class="occhiello">Napoleon Hill</cite>
    </blockquote>
    <p class="hero-centro__sotto">Associazione di Promozione Sociale impegnata nella formazione e nella crescita personale</p>
    <div class="azioni" style="justify-content:center">{BTN_COMMUNITY}</div>
  </div>
</section>

<section class="pagina ampia">
  <div class="wrap due" style="grid-template-columns:minmax(0,4fr) minmax(0,7fr);align-items:center">
    <figure class="foto-segnaposto"><img src="assets/simbolo-colore.svg" alt="" width="64" height="63"><figcaption>Foto storica dell'Istituto<small>in arrivo</small></figcaption></figure>
    <div class="testo lead">
      <h2 class="t-1" style="margin-bottom:26px">Da oltre cinquant'anni, a Torino, un luogo dove imparare a scegliere.</h2>
      <p>L'Istituto delle Motivazioni è un'associazione di promozione sociale dedicata alla crescita personale. Organizza seminari di formazione dinamica, corsi sulla comunicazione ed esperienze che trasformano il modo in cui pensiamo, decidiamo e stiamo in relazione con gli altri.</p>
      <p>Non diciamo che cosa si deve fare per vivere al meglio, ma come si può realizzare un desiderio valido: con strumenti di conoscenza, esercizio e una comunità che accompagna.</p>
      <p style="margin-top:14px">{avviso('Testo nuovo in arrivo da Davide e Lorena')}</p>
      <div class="azioni" style="margin-top:28px">{BTN_COMMUNITY}</div>
    </div>
  </div>
</section>

<section class="pagina pagina--bianca ampia">
  <div class="wrap">
    <div class="intest"><span class="occhiello">Formazione e consulenze</span><h2 class="t-1" style="margin-top:12px">Prossimi eventi</h2></div>
    <div class="griglia griglia--3">
      {slot_evento()}
      {slot_evento()}
      {slot_evento()}
    </div>
  </div>
</section>

<section class="copertina citazione ampia">
  <div class="wrap">
    <p class="cit">«Il nostro comportamento è una funzione delle nostre decisioni, non delle condizioni in cui viviamo.»</p>
    <cite class="occhiello">Stephen R. Covey</cite>
  </div>
</section>

<section class="pagina ampia">
  <div class="wrap">
    <div class="intest"><span class="occhiello">Diventa socio</span><h2 class="t-1">La tessera associativa</h2><p class="lead">Aperta a chi condivide gli scopi dell'Istituto. Vale un anno sociale e dà accesso a tutte le attività.</p></div>
    {quota_block(ext(YAPLA_SOCI, 'Iscriviti su Yapla', 'btn btn--pieno'))}
  </div>
</section>

<section class="pagina pagina--bianca">
  <div class="wrap">
    <div class="intest"><h2 class="t-1">Resta in contatto</h2></div>
    <div class="due">
      <div>{NEWSLETTER}</div>
      {CANALI}
    </div>
  </div>
</section>
'''

# ---------------------------------------------------------------- FORMAZIONE
def corso(id_, occhiello, titolo, intro, programma, date='In programmazione'):
    return f'''<article class="pagina" id="{id_}" style="padding-block:0">
  <div class="wrap" style="padding-block:clamp(44px,6vw,80px);border-top:1px solid var(--oro)">
    <div class="due">
      <div>
        <span class="occhiello">{occhiello}</span>
        <h2 class="t-1" style="margin-top:14px">{titolo}</h2>
        <dl class="dati" style="margin-top:24px">
          <div><dt>Prossime date</dt><dd>{date}</dd></div>
          <div><dt>Segreteria e info</dt><dd>{segreteria()}</dd></div>
        </dl>
      </div>
      <div class="testo">{intro}<span class="occhiello occhiello--sezione">Programma</span>{programma}</div>
    </div>
  </div>
</article>'''

if YAPLA_CORSI:
    YAPLA_BTN = ext(YAPLA_CORSI, 'Vai ai corsi registrati', 'btn btn--pieno')
else:
    YAPLA_BTN = avviso('Link Yapla in arrivo')

FORMAZIONE = hero_interna('Formazione e consulenze', "I percorsi dell'Istituto",
    'Seminari residenziali, corsi in sede e incontri online.') + f'''
<section class="copertina" style="padding-block:0">
  <div class="wrap" style="padding-block:clamp(44px,6vw,80px);border-top:1px solid var(--oro)">
    <div class="due">
      <div><span class="occhiello">Corsi registrati</span><h2 class="t-1" style="margin-top:14px">Rivedi i seminari quando vuoi</h2></div>
      <div><p class="lead">Le registrazioni dei corsi e dei seminari già svolti sono disponibili su Yapla, la piattaforma associativa dell'Istituto.</p>
      <div class="azioni" style="margin-top:24px">{YAPLA_BTN}</div></div>
    </div>
  </div>
</section>
<section class="pagina stretta" style="padding-bottom:0">
  <div class="wrap">{avviso('Descrizioni dei corsi in revisione con Davide e Lorena')}</div>
</section>
''' + corso('formazione-dinamica', 'Seminario residenziale · quattro giorni', 'F.A.S.U.V.A. — Formazione Dinamica',
    '''<p>Il mondo muta a un ritmo sempre più rapido. Chi sa cogliere l'onda del cambiamento in modo consapevole vive meglio; chi vi oppone resistenza, anche senza accorgersene, incontra disagio e frustrazione: nella vita personale, nel lavoro, nelle relazioni.</p>
<p>Il Seminario di Formazione Dinamica è un percorso di quattro giornate consecutive per raggiungere progressivamente risultati validi e costruire strategie personali di autoefficacia: non che cosa si deve fare per vivere al meglio, ma come si può realizzare un desiderio valido.</p>''',
    '''<ul><li>Automotivazione: immagine dell'io, atteggiamento mentale, meta, desiderio</li><li>Autoefficacia: decisione, fede-fiducia, perseveranza</li><li>Rapporti interpersonali: ascolto, linguaggio, relazione</li><li>Verifica del lavoro svolto e dei risultati raggiunti</li></ul>
<p style="margin-top:14px">Didattica al mattino, palestra pratica al pomeriggio: visualizzazioni guidate, esercizi, diadi, lavoro di gruppo. Materiale didattico e attestato di partecipazione inclusi.</p>''') + corso('comunicazione', 'Seminario · in sede e online', 'F.A.S.U.V.A. — Comunicazione',
    '''<p>La maggior parte dei problemi che affliggono l'umanità è una conseguenza diretta di errori di comunicazione: tra popoli, in economia, in politica, nel lavoro, in famiglia, ovunque ci sia un rapporto interpersonale da gestire.</p>
<p>Ricordando la radice del termine comunicare, <em>fare il bene comune</em>, il seminario lavora sulla capacità di esprimersi, aprirsi e lasciarsi essere: liberando consapevolmente e guidando con intenzione le proprie potenzialità comunicative.</p>''',
    '''<ul><li>Filosofia e principi universali: ecologia della comunicazione</li><li>Che cos'è la comunicazione e come funziona</li><li>Dipendenza, indipendenza, interdipendenza</li><li>Comunicazione interna: la coscienza di sé. Comunicazione esterna: la consapevolezza</li><li>Linguaggio reattivo e proattivo, ascolto empatico</li><li>Mappe sociali e comportamenti antisociali</li><li>Valori e principi nei rapporti a lungo termine</li><li>Feedback comunicativo: il vocabolario che trasforma</li><li>Temperamenti, caratteri, personalità</li><li>Atteggiamenti limitanti che inquinano i rapporti</li><li>Come trasformare problemi in obiettivi</li></ul>
<p style="margin-top:14px">Palestra: visualizzazioni guidate, strategie di comunicazione, esercizi, diadi, lavoro di gruppo, applicazioni pratiche e verifiche. A tutti i partecipanti vengono consegnati il materiale didattico e l'attestato di partecipazione.</p>''') + '''
<section class="pagina pagina--bianca" id="altri" style="padding-block:0">
  <div class="wrap" style="padding-block:clamp(44px,6vw,80px)">
    <div class="intest"><span class="occhiello">Altri percorsi</span><h2 class="t-1">Esperienze che trasformano</h2><p class="lead">Percorsi esperienziali riservati ai soci.</p></div>
  </div>
</section>
''' + corso('reiki', 'Seminario · primo e secondo livello', 'Reiki',
    '''<p>Reiki significa energia vitale universale: <em>Rei</em> ne indica l'aspetto universale, <em>Ki</em> la manifestazione individuale in ogni essere vivente. Il percorso propone una filosofia e una tecnica per favorire la ricerca interiore, l'armonia e il contatto con sé a tutti i livelli: fisico, mentale, emozionale e spirituale, indipendentemente da religioni, culture e credi.</p>''',
    '''<p><strong>Primo livello.</strong> Centratura al cuore; mondo vitale e doppio eterico; energie (prana, fohat, kundalini); chakra e autotrattamento; trattamento veloce e completo; Reiki a minerali, vegetali, animali, esseri umani, pianeta; quattro iniziazioni.</p>
<p><strong>Secondo livello.</strong> Primo, secondo e terzo simbolo; iniziazione e potenziamento; trattamento mentale; trattamento a distanza, alle situazioni (passato, presente, futuro) e di gruppo.</p>''') + corso('pirobazia', 'Seminario esperienziale', 'Pirobazia',
    '''<p>Camminare sul fuoco, sani e salvi, trasforma la vita e rende consapevoli dell'enorme potenziale creativo della fiducia in se stessi. Il fuoco è da sempre simbolo della forza di autopurificazione naturale: chi lo usa per vivere al meglio sperimenta il potere motivante delle proprie mete e acquisisce strumenti per la gestione delle paure.</p>''',
    '''<p><strong>Primo livello.</strong> Comprensione e gestione della paura; padronanza e fiducia in sé; attenzione, coscienza e consapevolezza; superamento dei limiti e raggiungimento della meta; trasformazione della qualità della vita.</p>
<p><strong>Livelli successivi.</strong> Preparazione alle camminate di 14, 28 e 49 metri. Oltre il quarto livello, esercizi di pirobazia sperimentale sotto il controllo dei Maestri.</p>''') + corso('bando', 'Seminario · due giorni', 'Bando alle chiacchiere',
    '''<p>Un rito di magia cerimoniale semplice, diretto e praticabile in qualunque occasione, condotto da Claudio Marucchi e Franco Cassina. Lavora su tre piani: purificazione dell'ambiente e di chi pratica, potenziamento dei quattro elementi nella psiche (fuoco, acqua, aria, terra), protezione come scudo e sigillo nel tempo.</p>''',
    '''<p>Sabato e domenica, 9–20, a Torino. Posti limitati: 21. Il weekend è pensato per imparare l'esecuzione del rito e comprenderne pienamente il significato.</p>''') + '''
<section class="copertina">
  <div class="wrap due">
    <div><span class="occhiello">Non trovi quello che cerchi?</span><h2 class="t-1" style="margin-top:14px">Parliamone</h2></div>
    <div><p class="lead">La segreteria risponde a tutte le domande su date, sedi, quote e tessera.</p><div class="azioni" style="margin-top:24px"><a class="btn btn--pieno" href="contatti.html">Contatti</a><a class="btn btn--linea" href="soci.html">Diventa socio</a></div></div>
  </div>
</section>
'''

# ---------------------------------------------------------------- CHI SIAMO
def persona():
    return '''<article class="persona">
        <div class="persona__foto"><img src="assets/simbolo-colore.svg" alt="" width="48" height="47"></div>
        <span class="occhiello">Ruolo</span>
        <h3>Nome e cognome</h3>
        <p>Breve presentazione in arrivo.</p>
      </article>'''

CHISIAMO = hero_interna('Chi siamo', 'Un istituto, una comunità',
    "A Torino da oltre cinquant'anni. Un'associazione di promozione sociale, apartitica e aconfessionale, che si regge sul volontariato dei soci.") + f'''
<section class="pagina ampia">
  <div class="wrap due" style="grid-template-columns:minmax(0,4fr) minmax(0,7fr);align-items:center">
    <div class="pannello"><img src="assets/supergrafica-oro.svg" alt=""><p class="firma">Istituto delle<br>Motivazioni<small>APS ETS</small></p></div>
    <div class="testo lead">
      <span class="occhiello">La storia</span><h2 class="t-1" style="margin:14px 0 26px">Un patrimonio costruito con le persone</h2>
      <p>L'Istituto delle Motivazioni nasce a Torino come luogo di studio e addestramento sulle filosofie dell'automotivazione che hanno segnato la nostra cultura: da Napoleon Hill a Stephen R. Covey, da Og Mandino a Omraam Mikhaël Aïvanhov.</p>
      <p>In oltre cinquant'anni di attività migliaia di persone hanno partecipato ai seminari di Formazione Dinamica e ai percorsi esperienziali. Molte sono rimaste: la comunità dei soci è ciò che l'Istituto ha di più prezioso, e continua a crescere attraverso incontri, seminari e relazioni.</p>
      <p>Dal 2022 l'associazione è Ente del Terzo Settore.</p>
    </div>
  </div>
</section>

<section class="pagina pagina--bianca ampia" id="staff">
  <div class="wrap">
    <div class="intest"><span class="occhiello">Le persone</span><h2 class="t-1">Consiglio direttivo e staff</h2><p class="lead">Chi guida l'Istituto e chi ne cura le attività, ognuno con il proprio incarico.</p></div>
    <p style="margin-bottom:32px">{avviso('Foto, nomi, incarichi e presentazioni in arrivo da Davide e Lorena')}</p>
    <div class="staff">
      {''.join(persona() for _ in range(10))}
    </div>
  </div>
</section>

<section class="copertina citazione">
  <div class="wrap">
    <p class="cit">«Voi riuscirete a dominare le vostre tendenze istintive solo con l'amore per un alto ideale. È un'aspirazione verso la bellezza, la bellezza spirituale che è fatta di purezza, di luce e di armonia.»</p>
    <cite class="occhiello">Omraam Mikhaël Aïvanhov</cite>
  </div>
</section>

<section class="pagina pagina--bianca">
  <div class="wrap">
    <div class="intest"><span class="occhiello">Il metodo</span><h2 class="t-1">Formazione dinamica</h2><p class="lead">La grande forza dei seminari è indicare non che cosa si deve fare per vivere al meglio, ma come si può realizzare un desiderio valido: attraverso filosofie convalidate da un'esperienza ripetuta, la cui sinergia si è rivelata feconda di risultati concreti e duraturi.</p>
    <p>{avviso('Testo in revisione con Davide e Lorena')}</p></div>
    <div class="griglia griglia--3">
      <article class="pilastro"><h3>Conoscere</h3><p>Principi e filosofia, immagine dell'io, atteggiamento mentale, meta, desiderio.</p></article>
      <article class="pilastro"><h3>Esercitare</h3><p>Palestra pratica: visualizzazioni guidate, diadi, lavoro di gruppo, applicazioni e verifiche.</p></article>
      <article class="pilastro"><h3>Trasformare</h3><p>Decisione, fede-fiducia, perseveranza: dal pensiero all'azione, con risultati che durano.</p></article>
    </div>
  </div>
</section>

<section class="pagina">
  <div class="wrap due">
    <div><span class="occhiello">L'associazione</span><h2 class="t-1" style="margin-top:14px">Che cosa ci proponiamo</h2>
    <dl class="dati" style="margin-top:24px">
      <div><dt>Forma</dt><dd>Associazione di promozione sociale, Ente del Terzo Settore (D.Lgs. 117/2017)</dd></div>
      <div><dt>Principi</dt><dd>Apartitica e aconfessionale; democrazia, partecipazione sociale, volontariato</dd></div>
      <div><dt>Sede legale</dt><dd>{SEDE}</dd></div>
      <div><dt>Info e segreteria</dt><dd>{segreteria()}</dd></div>
      <div><dt>C.F.</dt><dd>97875810018</dd></div>
    </dl></div>
    <div class="testo">
      <p>L'associazione è aperta a tutti coloro che ne condividono gli scopi e il numero degli iscritti è illimitato. Per i soci, i loro familiari e per terzi, avvalendosi del volontariato degli associati, l'Istituto si propone di:</p>
      <ul style="margin-top:12px">
        <li>promuovere gruppi di studio e addestramento;</li>
        <li>organizzare corsi, seminari e conferenze per divulgare i risultati delle ricerche;</li>
        <li>contribuire con scritti e documentazione a pubblicazioni sulle ricerche svolte;</li>
        <li>organizzare la partecipazione a eventi culturali: musei, mostre, teatro, musica;</li>
        <li>favorire la crescita culturale dei soci e lo sviluppo dell'aggregazione;</li>
        <li>svolgere attività di educazione, istruzione e formazione, culturali e ricreative di interesse sociale;</li>
        <li>promuovere i diritti umani, civili e sociali, le pari opportunità e le iniziative di aiuto reciproco.</li>
      </ul>
      <p style="margin-top:20px"><a class="link" href="statuto.html">Leggi il nostro statuto</a></p>
      <p style="margin-top:20px">Chi desidera sostenere l'Istituto come benefattore può scrivere alla segreteria: c'è un progetto umanistico ambizioso di cui parlare.</p>
    </div>
  </div>
</section>

<section class="pagina pagina--bianca">
  <div class="wrap">
    <div class="intest"><span class="occhiello">I nostri amici</span><h2 class="t-2">Realtà con cui collaboriamo</h2></div>
    <ul class="azioni" style="gap:12px 28px">
      <li>{ext('http://www.physiological-regulation-therapy.eu/', 'Physiological Regulation Therapy')}</li>
      <li>{ext('http://www.centrohara.it/', 'Centro Hara')}</li>
      <li>{ext('http://www.piccoliospedali.it/', 'Piccoli Ospedali')}</li>
      <li>{ext('http://www.edizioniavatar.com/', 'Edizioni Avatar')}</li>
      <li>{ext('http://www.manlife.org/', 'Manlife')}</li>
    </ul>
  </div>
</section>
'''

# ---------------------------------------------------------------- STATUTO
STATUTO = hero_interna('Il nostro statuto', 'Chi siamo, per statuto',
    'Associazione di promozione sociale ed Ente del Terzo Settore, ai sensi del D.Lgs. 117/2017.') + f'''
<section class="pagina ampia">
  <div class="wrap due">
    <div><span class="occhiello">I dati</span><h2 class="t-1" style="margin-top:14px">L'associazione</h2>
    <dl class="dati" style="margin-top:24px">
      <div><dt>Denominazione</dt><dd>Istituto delle Motivazioni APS ETS</dd></div>
      <div><dt>Forma</dt><dd>Associazione di promozione sociale, Ente del Terzo Settore</dd></div>
      <div><dt>Principi</dt><dd>Apartitica e aconfessionale; democrazia, partecipazione sociale, volontariato</dd></div>
      <div><dt>Sede legale</dt><dd>{SEDE}</dd></div>
      <div><dt>C.F.</dt><dd>97875810018</dd></div>
    </dl>
    <div class="azioni" style="margin-top:28px">{avviso('Statuto completo in PDF in arrivo')}</div></div>
    <div class="testo">
      <span class="occhiello">Gli scopi</span>
      <p style="margin-top:14px">L'associazione è aperta a tutti coloro che ne condividono gli scopi e il numero degli iscritti è illimitato. Per i soci, i loro familiari e per terzi, avvalendosi del volontariato degli associati, l'Istituto si propone di:</p>
      <ul style="margin-top:12px">
        <li>promuovere gruppi di studio e addestramento;</li>
        <li>organizzare corsi, seminari e conferenze per divulgare i risultati delle ricerche;</li>
        <li>contribuire con scritti e documentazione a pubblicazioni sulle ricerche svolte;</li>
        <li>organizzare la partecipazione a eventi culturali: musei, mostre, teatro, musica;</li>
        <li>favorire la crescita culturale dei soci e lo sviluppo dell'aggregazione;</li>
        <li>svolgere attività di educazione, istruzione e formazione, culturali e ricreative di interesse sociale;</li>
        <li>promuovere i diritti umani, civili e sociali, le pari opportunità e le iniziative di aiuto reciproco.</li>
      </ul>
    </div>
  </div>
</section>
'''

# ---------------------------------------------------------------- SOCI
SOCI = hero_interna('Diventa socio', 'La tessera associativa',
    f"Aperta a chi condivide gli scopi dell'Istituto. Ci si iscrive online su Yapla: quota annuale € {QUOTA}.",
    ext(YAPLA_SOCI, 'Iscriviti su Yapla', 'btn btn--pieno')) + f'''
<section class="pagina ampia">
  <div class="wrap">
    {quota_block(ext(YAPLA_SOCI, 'Iscriviti su Yapla', 'btn btn--pieno'))}
    <p style="margin-top:22px">{avviso('Testo di "Cosa comprende" in revisione con Davide e Lorena')}</p>
  </div>
</section>
'''

# ---------------------------------------------------------------- RISORSE
def risorsa(tipo, titolo, testo):
    return f'''<article class="risorsa">
        <div class="risorsa__media"><img src="assets/supergrafica-oro.svg" alt=""><span class="risorsa__stato">In arrivo</span></div>
        <span class="occhiello">{tipo}</span>
        <h3>{titolo}</h3>
        <p>{testo}</p>
      </article>'''

RISORSE = hero_interna('Risorse gratuite', 'Per cominciare, senza impegno',
    'Video brevi di presentazione, le meditazioni del giovedì e altri materiali per conoscere il metodo dell\'Istituto.') + f'''
<section class="pagina ampia">
  <div class="wrap">
    <div class="intest"><span class="occhiello">Video</span><h2 class="t-1">Presentazioni brevi</h2><p class="lead">Pochi minuti per conoscere l'Istituto, i seminari e chi li conduce.</p></div>
    <div class="griglia griglia--3">
      {risorsa('Video', "Che cos'è l'Istituto delle Motivazioni", 'La storia, il metodo e la comunità, in breve.')}
      {risorsa('Video', 'La Formazione Dinamica', 'Che cosa succede nei quattro giorni del seminario.')}
      {risorsa('Video', 'Le persone', "Chi conduce i seminari e cura le attività dell'Istituto.")}
    </div>
  </div>
</section>
<section class="pagina pagina--bianca ampia">
  <div class="wrap">
    <div class="intest"><span class="occhiello">Ogni giovedì</span><h2 class="t-1">Le meditazioni del giovedì</h2><p class="lead">Le registrazioni delle meditazioni guidate del giovedì, da ascoltare quando vuoi.</p></div>
    <div class="griglia griglia--3">
      {risorsa('Meditazione', 'Prima meditazione', 'Registrazione in arrivo.')}
      {risorsa('Meditazione', 'Seconda meditazione', 'Registrazione in arrivo.')}
      {risorsa('Meditazione', 'Terza meditazione', 'Registrazione in arrivo.')}
    </div>
  </div>
</section>
<section class="copertina">
  <div class="wrap due">
    <div><span class="occhiello">Nuove risorse</span><h2 class="t-1" style="margin-top:14px">Non perderti le prossime</h2></div>
    <div><p class="lead">Nella community WhatsApp avvisiamo quando pubblichiamo nuovi video e meditazioni.</p><div class="azioni" style="margin-top:24px">{BTN_COMMUNITY}</div></div>
  </div>
</section>
'''

# ---------------------------------------------------------------- COLLABORA
COLLABORA = hero_interna('Collabora con IdM', "Entra nello staff dell'Istituto",
    "Cerchiamo persone che vogliano mettere tempo e competenze al servizio dell'Istituto e della sua comunità.") + f'''
<section class="pagina ampia">
  <div class="wrap">
    <div class="intest"><span class="occhiello">Le figure che cerchiamo</span><h2 class="t-1">Dove puoi dare una mano</h2></div>
    <p>{avviso("Elenco delle figure in arrivo dall'Istituto")}</p>
  </div>
</section>
<section class="pagina pagina--bianca">
  <div class="wrap due">
    <div><span class="occhiello">Candidarsi</span><h2 class="t-1" style="margin-top:14px">Scrivici</h2></div>
    <div class="testo lead">
      <p>Scrivi a {EMAIL} con oggetto «Collaborazione»: raccontaci chi sei, che cosa sai fare e quanto tempo puoi dedicare.</p>
      <p>Per un primo contatto puoi anche chiamare la segreteria: {ANGELO[0]}, {ANGELO[1]}.</p>
    </div>
  </div>
</section>
'''

# ---------------------------------------------------------------- CONTATTI
def recapito(etichetta, dato, copia, extra=''):
    return f'''<div class="recapito"><span class="occhiello">{etichetta}</span><p class="recapito__dato">{dato}</p><div class="recapito__azioni"><button class="copia" type="button" data-copia="{copia}">Copia</button>{extra}</div></div>'''

CONTATTI = hero_interna('Contatti', 'Scrivici o chiamaci',
    'La segreteria risponde a telefono, email e WhatsApp.') + f'''
<section class="pagina">
  <div class="wrap">
    <div class="recapiti">
      {recapito('Info e segreteria', ANGELO[1], ANGELO[2], f'<span class="etichetta">{ANGELO[0]}</span>')}
      {recapito('Assistenza tecnica', VINCENZO[1], VINCENZO[2], f'<span class="etichetta">{VINCENZO[0]}</span>')}
      {recapito('Email', EMAIL, EMAIL)}
    </div>
  </div>
</section>

<section class="pagina pagina--bianca">
  <div class="wrap">
    <div class="intest"><span class="occhiello">Canali</span><h2 class="t-1">Dove ci trovi online</h2></div>
    {CANALI}
  </div>
</section>

<section class="copertina" id="newsletter">
  <div class="wrap due">
    <div><span class="occhiello">Newsletter</span><h2 class="t-1" style="margin-top:14px">Resta in contatto</h2></div>
    <div>{NEWSLETTER}</div>
  </div>
</section>
'''

# ---------------------------------------------------------------- scrittura
PAGES = {
    'index.html': ('Istituto delle Motivazioni', 'Istituto delle Motivazioni APS ETS, Torino. Associazione di Promozione Sociale impegnata nella formazione e nella crescita personale.', HOME),
    'formazione.html': ('Formazione e consulenze · Istituto delle Motivazioni', "Seminari residenziali, corsi in sede e incontri online dell'Istituto delle Motivazioni APS ETS.", FORMAZIONE),
    'chi-siamo.html': ('Chi siamo · Istituto delle Motivazioni', "Storia, persone, metodo e scopi dell'Istituto delle Motivazioni APS ETS di Torino.", CHISIAMO),
    'statuto.html': ('Il nostro statuto · Istituto delle Motivazioni', "Dati, forma giuridica e scopi statutari dell'Istituto delle Motivazioni APS ETS.", STATUTO),
    'soci.html': ('Diventa socio · Istituto delle Motivazioni', "La tessera associativa annuale dell'Istituto delle Motivazioni: cosa comprende e come iscriversi su Yapla.", SOCI),
    'risorse.html': ('Risorse gratuite · Istituto delle Motivazioni', "Video di presentazione, meditazioni del giovedì e altri materiali gratuiti dell'Istituto delle Motivazioni.", RISORSE),
    'collabora.html': ('Collabora con IdM · Istituto delle Motivazioni', "Le figure che l'Istituto delle Motivazioni cerca per il suo staff e come candidarsi.", COLLABORA),
    'contatti.html': ('Contatti · Istituto delle Motivazioni', "Segreteria, assistenza tecnica, email e canali dell'Istituto delle Motivazioni APS ETS.", CONTATTI),
}

SEARCH = '\n<meta name="claude:search" content="Sito dell\'Istituto delle Motivazioni, associazione di promozione sociale di Torino dedicata alla formazione e alla crescita personale. Si sfogliano seminari e corsi, la storia e le persone dell\'Istituto, lo statuto e come diventare soci. Pagine blu e crema con dettagli oro e il grande simbolo IdM.">'

def pagina(fn, title, desc, body):
    return f'''<!doctype html>
<html lang="it">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>{title}</title>
<meta name="description" content="{desc}">{SEARCH if fn == "index.html" else ""}
<meta name="claude:viewport-fit-sides" content="cover">
<link rel="icon" type="image/svg+xml" href="assets/simbolo-colore.svg">
{FONTS}
<link rel="stylesheet" href="style.css?v={VER}">
</head>
<body>
{header(fn)}
<main>
{body}
</main>
{FOOTER}
</body>
</html>
'''

def redirect(dest):
    return f'''<!doctype html>
<html lang="it"><head><meta charset="utf-8"><title>Istituto delle Motivazioni</title>
<meta http-equiv="refresh" content="0; url={dest}"><link rel="canonical" href="{dest}"></head>
<body><p><a href="{dest}">Vai alla pagina</a></p></body></html>
'''

for fn, (title, desc, body) in PAGES.items():
    with open(os.path.join(OUT, fn), 'w') as f:
        f.write(pagina(fn, title, desc, body))
# vecchi indirizzi
for old in ('seminari.html', 'fasuva-4.html'):
    with open(os.path.join(OUT, old), 'w') as f:
        f.write(redirect('formazione.html'))
print('ok', list(PAGES))
