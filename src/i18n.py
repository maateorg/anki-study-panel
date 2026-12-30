"""Translations. The Spanish text is the key; each tuple is ordered (en, fr, de, pt)."""

IDIOMAS = [("auto", "Automático"), ("es", "Español"), ("en", "English"), ("fr", "Français"),
           ("de", "Deutsch"), ("pt", "Português")]
_ORDEN = ("en", "fr", "de", "pt")

T = {
    "<p>Panel de exámenes: %s</p>": ("<p>Exam panel: %s</p>", "<p>Panneau d'examens : %s</p>", "<p>Prüfungspanel: %s</p>", "<p>Painel de exames: %s</p>"),
    "<p>Panel de estudio: %s</p>": ("<p>Study panel: %s</p>", "<p>Panneau d'étude : %s</p>", "<p>Lernpanel: %s</p>", "<p>Painel de estudo: %s</p>"),
    "Personalizar panel…": ("Customize panel…", "Personnaliser le panneau…", "Panel anpassen…", "Personalizar painel…"),
    "¿Borrar el examen «%s»? Tus tarjetas no se tocan.": ("Delete the exam “%s”? Your cards are not touched.", "Supprimer l'examen « %s » ? Vos cartes ne sont pas touchées.", "Prüfung „%s“ löschen? Deine Karten bleiben unverändert.", "Apagar o exame «%s»? Os seus cartões não são alterados."),
    "Ya estás en un mazo de refuerzo.": ("You are already in a review-the-mistakes deck.", "Vous êtes déjà dans un paquet de renforcement.", "Du bist bereits in einem Wiederholungsstapel.", "Já está num baralho de reforço."),
    "No has fallado nada en los últimos 7 días en este mazo.": ("No mistakes in this deck in the last 7 days.", "Aucune erreur dans ce paquet depuis 7 jours.", "Keine Fehler in diesem Stapel in den letzten 7 Tagen.", "Sem erros neste baralho nos últimos 7 dias."),
    "Azul": ("Blue", "Bleu", "Blau", "Azul"), "Verde": ("Green", "Vert", "Grün", "Verde"),
    "Violeta": ("Violet", "Violet", "Violett", "Violeta"), "Naranja": ("Orange", "Orange", "Orange", "Laranja"),
    "Rosa": ("Pink", "Rose", "Rosa", "Rosa"), "Gris": ("Gray", "Gris", "Grau", "Cinzento"),
    "Resumen de hoy": ("Today's summary", "Résumé du jour", "Tagesübersicht", "Resumo de hoje"),
    "Exámenes": ("Exams", "Examens", "Prüfungen", "Exames"),
    "Actividad (mapa de calor)": ("Activity (heatmap)", "Activité (carte de chaleur)", "Aktivität (Heatmap)", "Atividade (mapa de calor)"),
    "Avance por temas": ("Progress by topic", "Progrès par thème", "Fortschritt nach Thema", "Progresso por tema"),
    "Métricas al entrar en un mazo": ("Metrics on the deck screen", "Statistiques sur l'écran du paquet", "Kennzahlen im Stapel", "Métricas ao abrir um baralho"),
    "Personalizar panel": ("Customize panel", "Personnaliser le panneau", "Panel anpassen", "Personalizar painel"),
    "Opcional: aparece arriba de tus mazos": ("Optional: shown above your decks", "Facultatif : affiché au-dessus des paquets", "Optional: erscheint über deinen Stapeln", "Opcional: aparece acima dos baralhos"),
    "Personalizado ": ("Custom ", "Personnalisé ", "Eigene ", "Personalizado "),
    "Otro…": ("Other…", "Autre…", "Andere…", "Outra…"),
    "Título": ("Title", "Titre", "Titel", "Título"), "Color": ("Color", "Couleur", "Farbe", "Cor"),
    "Idioma": ("Language", "Langue", "Sprache", "Idioma"), "Automático": ("Automatic", "Automatique", "Automatisch", "Automático"),
    "Pomodoro: bloque de estudio": ("Pomodoro: focus block", "Pomodoro : bloc de travail", "Pomodoro: Lernblock", "Pomodoro: bloco de estudo"),
    "Pomodoro: descanso corto": ("Pomodoro: short break", "Pomodoro : pause courte", "Pomodoro: kurze Pause", "Pomodoro: pausa curta"),
    "Pomodoro: descanso largo (cada 4)": ("Pomodoro: long break (every 4)", "Pomodoro : pause longue (tous les 4)", "Pomodoro: lange Pause (jede 4.)", "Pomodoro: pausa longa (a cada 4)"),
    "Marcar en rojo por debajo de": ("Highlight in red below", "Signaler en rouge sous", "Rot markieren unter", "Marcar a vermelho abaixo de"),
    "Mostrar": ("Show", "Afficher", "Anzeigen", "Mostrar"),
    "Guardar": ("Save", "Enregistrer", "Speichern", "Guardar"), "Cancelar": ("Cancel", "Annuler", "Abbrechen", "Cancelar"),
    "Mi progreso en Anki": ("My Anki progress", "Mes progrès sur Anki", "Mein Anki-Fortschritt", "O meu progresso no Anki"),
    "%d días de racha · %d repasos en los últimos 30 días · %d %% de aciertos. #Anki": ("%d-day streak · %d reviews in the last 30 days · %d %% correct. #Anki", "%d jours d'affilée · %d révisions en 30 jours · %d %% de réussite. #Anki", "%d Tage in Folge · %d Wiederholungen in 30 Tagen · %d %% richtig. #Anki", "%d dias seguidos · %d revisões nos últimos 30 dias · %d %% de acertos. #Anki"),
    "Mi progreso a %d/%d/%d": ("My progress on %d/%d/%d", "Mes progrès au %d/%d/%d", "Mein Stand am %d.%d.%d", "O meu progresso a %d/%d/%d"),
    "días de racha": ("day streak", "jours d'affilée", "Tage in Folge", "dias seguidos"),
    "repasos en 30 días": ("reviews in 30 days", "révisions en 30 jours", "Wdh. in 30 Tagen", "revisões em 30 dias"),
    "de aciertos": ("correct", "de réussite", "richtig", "de acertos"),
    "tarjetas estudiadas": ("cards studied", "cartes étudiées", "Karten gelernt", "cartões estudados"),
    "Actividad": ("Activity", "Activité", "Aktivität", "Atividade"),
    "%s repasos en total · hecho con Anki": ("%s reviews in total · made with Anki", "%s révisions au total · fait avec Anki", "%s Wiederholungen insgesamt · mit Anki erstellt", "%s revisões no total · feito com Anki"),
    "Compartir mi progreso": ("Share my progress", "Partager mes progrès", "Meinen Fortschritt teilen", "Partilhar o meu progresso"),
    "Imagen copiada: pégala con Ctrl+V.": ("Image copied: paste it with Ctrl+V.", "Image copiée : collez-la avec Ctrl+V.", "Bild kopiert: mit Strg+V einfügen.", "Imagem copiada: cole com Ctrl+V."),
    "Guardada en %s": ("Saved to %s", "Enregistrée dans %s", "Gespeichert unter %s", "Guardada em %s"),
    "No he podido guardar la imagen.": ("The image could not be saved.", "Impossible d'enregistrer l'image.", "Das Bild konnte nicht gespeichert werden.", "Não foi possível guardar a imagem."),
    "![Mi progreso en Anki](%s)": ("![My Anki progress](%s)", "![Mes progrès sur Anki](%s)", "![Mein Anki-Fortschritt](%s)", "![O meu progresso no Anki](%s)"),
    "Sube el PNG a tu repositorio y pega la línea copiada en el README.": ("Upload the PNG to your repository and paste the copied line into the README.", "Ajoutez le PNG à votre dépôt et collez la ligne copiée dans le README.", "Lade das PNG ins Repository und füge die Zeile ins README ein.", "Envie o PNG para o repositório e cole a linha copiada no README."),
    "Copiar imagen": ("Copy image", "Copier l'image", "Bild kopieren", "Copiar imagem"),
    "Guardar PNG": ("Save PNG", "Enregistrer PNG", "PNG speichern", "Guardar PNG"),
    "En X y LinkedIn se abre la publicación con el texto: pega la imagen con Ctrl+V y decide si publicas.": ("X and LinkedIn open a draft with the text: paste the image with Ctrl+V and decide whether to post.", "X et LinkedIn ouvrent un brouillon avec le texte : collez l'image avec Ctrl+V et publiez si vous voulez.", "X und LinkedIn öffnen einen Entwurf mit Text: Bild mit Strg+V einfügen und selbst entscheiden.", "O X e o LinkedIn abrem um rascunho com o texto: cole a imagem com Ctrl+V e decida se publica."),
    "No entiendo el día «%s». Escríbelo como 1/1.": ("I can't read the day “%s”. Write it as 1/1 (day/month).", "Jour « %s » non reconnu. Écrivez-le ainsi : 1/1 (jour/mois).", "Tag „%s“ nicht erkannt. Schreibe ihn als 1/1 (Tag/Monat).", "Não entendo o dia «%s». Escreva como 1/1."),
    "Editar examen": ("Edit exam", "Modifier l'examen", "Prüfung bearbeiten", "Editar exame"),
    "Añadir examen": ("Add exam", "Ajouter un examen", "Prüfung hinzufügen", "Adicionar exame"),
    "Si lo dejas vacío, el nombre del mazo": ("If empty, the deck name", "Si vide, le nom du paquet", "Leer = Name des Stapels", "Se vazio, o nome do baralho"),
    "Opcional, por ejemplo: 1/1, 6/1": ("Optional, day/month: 1/1, 6/1", "Facultatif, jour/mois : 1/1, 6/1", "Optional, Tag/Monat: 1/1, 6/1", "Opcional, por exemplo: 1/1, 6/1"),
    "Mazo": ("Deck", "Paquet", "Stapel", "Baralho"), "Nombre": ("Name", "Nom", "Name", "Nome"),
    "Día del examen": ("Exam date", "Date de l'examen", "Prüfungstag", "Data do exame"),
    "Acabar las nuevas el": ("Finish new cards by", "Finir les nouvelles le", "Neue Karten fertig bis", "Terminar as novas a"),
    "Días de descanso": ("Rest days", "Jours de repos", "Ruhetage", "Dias de descanso"),
    "El objetivo diario de tarjetas nuevas se calcula solo.": ("The daily goal of new cards is calculated for you.", "L'objectif quotidien de nouvelles cartes est calculé automatiquement.", "Das Tagesziel für neue Karten wird berechnet.", "A meta diária de cartões novos é calculada automaticamente."),
    "Primero crea un mazo.": ("Create a deck first.", "Créez d'abord un paquet.", "Erstelle zuerst einen Stapel.", "Crie primeiro um baralho."),
    "El día para acabar las nuevas no puede ser posterior al examen.": ("The finish date can't be after the exam.", "La date de fin ne peut pas suivre l'examen.", "Das Enddatum darf nicht nach der Prüfung liegen.", "A data final não pode ser posterior ao exame."),
    "Refuerzo · ": ("Mistakes · ", "Renfort · ", "Fehler · ", "Reforço · "),
    "1. Repasos": ("1. Reviews", "1. Révisions", "1. Wiederholungen", "1. Revisões"),
    "2. Aprendiendo": ("2. Learning", "2. En apprentissage", "2. Lernen", "2. A aprender"),
    "3. Nuevas (dos pasos cada una)": ("3. New (two steps each)", "3. Nouvelles (deux étapes chacune)", "3. Neue (je zwei Schritte)", "3. Novas (dois passos cada)"),
    "Aciertas pocos repasos. Antes de meter nuevas, usa «Reforzar falladas».": ("Your review success is low. Use “Review mistakes” before adding new cards.", "Peu de réussite aux révisions. Utilisez « Revoir les erreurs » avant d'ajouter des nouvelles.", "Wenige richtige Wiederholungen. Nutze erst „Fehler wiederholen“.", "Acerta poucas revisões. Use «Rever erros» antes de juntar novas."),
    "Hay muchos repasos acumulados: hazlos primero, en bloques de 25 minutos.": ("Many reviews piled up: do them first, in focus blocks.", "Beaucoup de révisions en attente : faites-les d'abord, par blocs.", "Viele Wiederholungen offen: erledige sie zuerst, in Blöcken.", "Muitas revisões acumuladas: faça-as primeiro, por blocos."),
    "Empieza por los repasos y contesta antes de destapar.": ("Start with reviews and answer before revealing. Write out long answers.", "Commencez par les révisions et répondez avant de révéler. Rédigez les réponses longues.", "Beginne mit Wiederholungen und antworte vor dem Aufdecken. Lange Antworten schriftlich.", "Comece pelas revisões e responda antes de revelar. Escreva as respostas longas."),
    "Repasos al día. Buen momento para nuevas o ejercicios.": ("Reviews are up to date. Good time for new cards or exercises.", "Révisions à jour. Bon moment pour des nouvelles ou des exercices.", "Alles wiederholt. Gute Zeit für Neues oder Übungen.", "Revisões em dia. Boa altura para novas ou exercícios."),
    "Faltan datos todavía.": ("Not enough data yet.", "Pas encore assez de données.", "Noch zu wenig Daten.", "Ainda sem dados suficientes."),
    "Hoy": ("Today", "Auj.", "Heute", "Hoje"),
    "Mañana (6–14 h)": ("Morning (6–14 h)", "Matin (6–14 h)", "Vormittag (6–14 Uhr)", "Manhã (6–14 h)"),
    "Tarde (14–21 h)": ("Afternoon (14–21 h)", "Après-midi (14–21 h)", "Nachmittag (14–21 Uhr)", "Tarde (14–21 h)"),
    "Noche (21–6 h)": ("Night (21–6 h)", "Nuit (21–6 h)", "Nacht (21–6 Uhr)", "Noite (21–6 h)"),
    " (mejor)": (" (best)", " (meilleur)", " (beste)", " (melhor)"),
    "Reforzar falladas (7 días)": ("Review mistakes (7 days)", "Revoir les erreurs (7 jours)", "Fehler wiederholen (7 Tage)", "Rever erros (7 dias)"),
    "Ver falladas": ("Browse mistakes", "Voir les erreurs", "Fehler ansehen", "Ver erros"),
    "Plan de hoy · %d min": ("Today's plan · %d min", "Plan du jour · %d min", "Plan für heute · %d Min", "Plano de hoje · %d min"),
    "Tu rendimiento": ("Your performance", "Vos résultats", "Deine Leistung", "O seu desempenho"),
    "Acierto en repasos (30 días)": ("Review success (30 days)", "Réussite aux révisions (30 j)", "Erfolg bei Wdh. (30 Tage)", "Acerto nas revisões (30 dias)"),
    "Respuestas hoy": ("Answers today", "Réponses aujourd'hui", "Antworten heute", "Respostas hoje"),
    "Tiempo hoy": ("Time today", "Temps aujourd'hui", "Zeit heute", "Tempo hoje"),
    "Acierto hoy": ("Success today", "Réussite aujourd'hui", "Erfolg heute", "Acerto hoje"),
    "Dominio del mazo": ("Deck mastery", "Maîtrise du paquet", "Stapel-Beherrschung", "Domínio do baralho"),
    "consolidadas": ("mature", "consolidées", "gefestigt", "consolidados"),
    "jóvenes": ("young", "jeunes", "jung", "jovens"), "aprendiendo": ("learning", "en apprentissage", "im Lernen", "a aprender"),
    "sin ver": ("unseen", "non vues", "ungesehen", "por ver"),
    "Puntos débiles": ("Weak spots", "Points faibles", "Schwachstellen", "Pontos fracos"),
    "Cuándo rindes más": ("When you do best", "Vos meilleures heures", "Beste Lernzeit", "Quando rende mais"),
    "Repasos de los próximos 7 días": ("Reviews in the next 7 days", "Révisions des 7 prochains jours", "Wiederholungen der nächsten 7 Tage", "Revisões dos próximos 7 dias"),
    "media de 30 días: %d%%": ("30-day average: %d%%", "moyenne 30 jours : %d%%", "30-Tage-Schnitt: %d%%", "média de 30 dias: %d%%"),
    "sin referencia": ("no reference yet", "pas de référence", "kein Vergleich", "sem referência"),
    "Pendiente hoy": ("Left today", "Reste aujourd'hui", "Heute offen", "Falta hoje"),
    "%d tarjetas, sin contar opcionales": ("%d cards, optional decks excluded", "%d cartes, hors paquets facultatifs", "%d Karten, ohne optionale", "%d cartões, sem os opcionais"),
    "Estudiado hoy": ("Studied today", "Étudié aujourd'hui", "Heute gelernt", "Estudado hoje"),
    "%d respuestas": ("%d answers", "%d réponses", "%d Antworten", "%d respostas"),
    "Aciertos hoy": ("Correct today", "Réussite du jour", "Heute richtig", "Acertos hoje"),
    "Racha": ("Streak", "Série", "Serie", "Sequência"),
    "día": ("day", "jour", "Tag", "dia"), "días": ("days", "jours", "Tage", "dias"),
    "mañana vencen %d": ("%d due tomorrow", "%d prévues demain", "%d morgen fällig", "%d amanhã"),
    "Estudiar": ("Study", "Étudier", "Lernen", "Estudar"), "Editar": ("Edit", "Modifier", "Bearbeiten", "Editar"),
    "Borrar": ("Delete", "Supprimer", "Löschen", "Apagar"),
    "Este examen ya pasó": ("This exam is over", "Cet examen est passé", "Diese Prüfung ist vorbei", "Este exame já passou"),
    "No encuentro el mazo «%s»": ("Deck “%s” not found", "Paquet « %s » introuvable", "Stapel „%s“ nicht gefunden", "Baralho «%s» não encontrado"),
    "Hoy toca descanso": ("Rest day", "Jour de repos", "Heute Ruhetag", "Hoje é descanso"),
    "Objetivo de nuevas cumplido": ("New-card goal reached", "Objectif atteint", "Tagesziel erreicht", "Meta de novas cumprida"),
    "Faltan %d nuevas hoy": ("%d new cards left today", "Encore %d nouvelles aujourd'hui", "Heute noch %d neue", "Faltam %d novas hoje"),
    "Hoy te quedan unos %d min": ("About %d min left today", "Environ %d min restantes", "Heute noch ca. %d Min", "Faltam cerca de %d min"),
    "Más flojo: ": ("Weakest: ", "Point faible : ", "Am schwächsten: ", "Mais fraco: "),
    "Examen el ": ("Exam on ", "Examen le ", "Prüfung am ", "Exame a "),
    "nuevas hoy": ("new today", "nouvelles auj.", "neu heute", "novas hoje"),
    "repasos pendientes": ("reviews due", "révisions dues", "offene Wdh.", "revisões pendentes"),
    "aciertos 30 días": ("correct, 30 days", "réussite 30 j", "richtig, 30 Tage", "acertos 30 dias"),
    "visto": ("seen", "vu", "gesehen", "visto"), "consolidado": ("mature", "consolidé", "gefestigt", "consolidado"),
    "vistas · aciertos en repasos": ("seen · review success", "vues · réussite", "gesehen · Erfolgsquote", "vistos · acerto nas revisões"),
    "racha actual": ("current streak", "série actuelle", "aktuelle Serie", "sequência atual"),
    "mejor racha": ("best streak", "meilleure série", "beste Serie", "melhor sequência"),
    "media por día estudiado": ("average per study day", "moyenne par jour étudié", "Schnitt pro Lerntag", "média por dia estudado"),
    "días estudiados": ("days studied", "jours étudiés", "Lerntage", "dias estudados"),
    "Añadir tarjeta": ("Add card", "Ajouter une carte", "Karte hinzufügen", "Adicionar cartão"),
    "Crear mazo": ("Create deck", "Créer un paquet", "Stapel erstellen", "Criar baralho"),
    "Explorar tarjetas": ("Browse cards", "Parcourir les cartes", "Karten durchsuchen", "Explorar cartões"),
    "Compartir": ("Share", "Partager", "Teilen", "Partilhar"), "Personalizar": ("Customize", "Personnaliser", "Anpassen", "Personalizar"),
    " por temas": (" by topic", " par thème", " nach Thema", " por tema"),
    "Foco": ("Focus", "Travail", "Fokus", "Foco"), "Descanso": ("Break", "Pause", "Pause", "Pausa"),
    "Descanso largo": ("Long break", "Longue pause", "Lange Pause", "Pausa longa"),
    " (pausa)": (" (paused)", " (en pause)", " (angehalten)", " (em pausa)"),
    "Bloque terminado (%d hoy). Levántate y descansa.": ("Block done (%d today). Stand up and rest.", "Bloc terminé (%d aujourd'hui). Levez-vous et reposez-vous.", "Block fertig (%d heute). Steh auf und mach Pause.", "Bloco terminado (%d hoje). Levante-se e descanse."),
    "Fin del descanso. Pulsa Pomodoro para el siguiente bloque.": ("Break over. Click Pomodoro for the next block.", "Pause terminée. Cliquez sur Pomodoro pour le bloc suivant.", "Pause vorbei. Klicke auf Pomodoro für den nächsten Block.", "Fim da pausa. Clique em Pomodoro para o bloco seguinte."),
    "Clic: empezar o pausar (Ctrl+Mayús+P)": ("Click: start or pause (Ctrl+Shift+P)", "Clic : démarrer ou suspendre (Ctrl+Maj+P)", "Klick: starten oder anhalten (Strg+Umschalt+P)", "Clique: iniciar ou pausar (Ctrl+Shift+P)"),
    "Pomodoro: empezar o pausar": ("Pomodoro: start or pause", "Pomodoro : démarrer ou suspendre", "Pomodoro: starten/anhalten", "Pomodoro: iniciar ou pausar"),
    "Pomodoro: reiniciar": ("Pomodoro: reset", "Pomodoro : réinitialiser", "Pomodoro: zurücksetzen", "Pomodoro: reiniciar"),
    'Predicción del examen': ('Exam forecast', "Prévision d'examen", 'Prüfungsprognose', 'Previsão do exame'),
    'Sufijos de mazos opcionales': ('Optional deck suffixes', 'Suffixes des paquets facultatifs', 'Endungen optionaler Stapel', 'Sufixos de baralhos opcionais'),
    'Submazos que se agrupan con su tema': ('Subdecks grouped with their topic', 'Sous-paquets regroupés avec leur thème', 'Unterstapel, die zum Thema zählen', 'Sub-baralhos agrupados com o tema'),
    'Descansar cada': ('Rest every', 'Repos chaque', 'Ruhetag jeden', 'Descansar todas as'),
    'Activa FSRS en las opciones del mazo para predecir cuánto recordarás.': ('Enable FSRS in the deck options to predict how much you will remember.', 'Activez FSRS dans les options du paquet pour prévoir ce que vous retiendrez.', 'Aktiviere FSRS in den Stapeloptionen für eine Prognose.', 'Ative o FSRS nas opções do baralho para prever o que vai recordar.'),
    'Recuerdo estimado el día del examen si dejas de repasar hoy: %d%% (%d tarjetas)': ('Estimated recall on exam day if you stop reviewing today: %d%% (%d cards)', "Rappel estimé le jour de l'examen si vous arrêtez aujourd'hui : %d%% (%d cartes)", 'Geschätzte Erinnerung am Prüfungstag, wenn du heute aufhörst: %d%% (%d Karten)', 'Memória estimada no dia do exame se parar hoje: %d%% (%d cartões)'),
    'El que más se te olvidará: %s (%d%%)': ('You will forget this one most: %s (%d%%)', 'Le plus vite oublié : %s (%d%%)', 'Am ehesten vergessen: %s (%d%%)', 'O que mais vai esquecer: %s (%d%%)'),
    'Carga estimada: %d respuestas al día; máximo %d el %d/%d': ('Estimated load: %d answers a day; peak of %d on %d/%d', 'Charge estimée : %d réponses par jour ; pic de %d le %d/%d', 'Geschätzte Last: %d Antworten pro Tag; Spitze %d am %d/%d', 'Carga estimada: %d respostas por dia; pico de %d a %d/%d'),
    'Ese día se dispara: adelanta trabajo o quita descansos.': ('That day spikes: work ahead or drop rest days.', "Ce jour-là explose : prenez de l'avance ou supprimez des repos.", 'An dem Tag wird es viel: arbeite vor oder streiche Ruhetage.', 'Nesse dia dispara: adiante trabalho ou retire descansos.'),
    'Exportar calendario': ('Export calendar', 'Exporter le calendrier', 'Kalender exportieren', 'Exportar calendário'),
    'Acabar las nuevas': ('Finish new cards', 'Finir les nouvelles', 'Neue Karten abschließen', 'Acabar as novas'),
}
T.update({
    "Avance del mazo": ("Deck progress", "Avancement du paquet", "Stapelfortschritt", "Progresso do baralho"),
    "Te quedan por ver": ("Still unseen", "Restent à voir", "Noch ungesehen", "Faltam ver"),
    "Tarjetas vistas": ("Cards seen", "Cartes vues", "Gesehene Karten", "Cartões vistos"),
    "%d de %d (%d%%)": ("%d of %d (%d%%)", "%d sur %d (%d%%)", "%d von %d (%d%%)", "%d de %d (%d%%)"),
    "Respuestas en total": ("Answers in total", "Réponses au total", "Antworten insgesamt", "Respostas no total"),
    "hoy": ("today", "aujourd'hui", "heute", "hoje"),
    "Acabas a %d al día (tu límite)": ("Done at %d a day (your limit)", "Fini à %d par jour (votre limite)", "Fertig bei %d pro Tag (dein Limit)", "Acaba a %d por dia (o seu limite)"),
    "Acabas a %d al día": ("Done at %d a day", "Fini à %d par jour", "Fertig bei %d pro Tag", "Acaba a %d por dia"),
    "Para acabar el %d/%d": ("To finish by %d/%d", "Pour finir le %d/%d", "Um am %d.%d fertig zu sein", "Para acabar a %d/%d"),
    "%d al día": ("%d a day", "%d par jour", "%d pro Tag", "%d por dia"),
    "Tiempo total en este mazo": ("Total time in this deck", "Temps total sur ce paquet", "Gesamtzeit in diesem Stapel", "Tempo total neste baralho"),
    "Segundos por respuesta": ("Seconds per answer", "Secondes par réponse", "Sekunden pro Antwort", "Segundos por resposta"),
    "Nuevas al día (últimos 7 días)": ("New per day (last 7 days)", "Nouvelles par jour (7 j)", "Neue pro Tag (7 Tage)", "Novas por dia (7 dias)"),
    "Falladas 4 veces o más": ("Failed 4 times or more", "Ratées 4 fois ou plus", "4-mal oder öfter falsch", "Falhadas 4 vezes ou mais"),
})

T.update({
    "Hoy · %d min": ("Today · %d min", "Aujourd'hui · %d min", "Heute · %d Min", "Hoje · %d min"),
    "por ver": ("unseen", "à voir", "ungesehen", "por ver"),
    "vistas": ("seen", "vues", "gesehen", "vistos"),
    "acabas": ("finish", "fin", "fertig", "fim"),
    "acabas a %d al día": ("done at %d a day", "fini à %d par jour", "fertig bei %d pro Tag", "fim a %d por dia"),
    "Para acabar el %d/%d necesitas %d al día": ("To finish by %d/%d you need %d a day", "Pour finir le %d/%d il faut %d par jour", "Um am %d.%d fertig zu sein: %d pro Tag", "Para acabar a %d/%d precisa de %d por dia"),
})

# fragments that appear inside HTML templates
T.update({
    "%d nuevas · %d repasos · %d min": ("%d new · %d reviews · %d min", "%d nouvelles · %d révisions · %d min",
                                        "%d neue · %d Wiederholungen · %d min", "%d novos · %d revisões · %d min"),
    "Más detalle": ("More detail", "Plus de détails", "Mehr Details", "Mais detalhes"),
    "Estadísticas y opciones": ("Statistics and options", "Statistiques et options", "Statistiken und Optionen", "Estatísticas e opções"),
})

T.update({
    "Recuerdo el día del examen": ("Recall on exam day", "Rappel le jour de l'examen", "Erinnerung am Prüfungstag", "Memória no dia do exame"),
    "Día más cargado": ("Busiest day", "Jour le plus chargé", "Vollster Tag", "Dia mais carregado"),
    "%d/%d · %d respuestas": ("%d/%d · %d answers", "%d/%d · %d réponses", "%d/%d · %d Antworten", "%d/%d · %d respostas"),
    "Aciertos en 30 días": ("Correct in 30 days", "Réussite sur 30 jours", "Richtig in 30 Tagen", "Acertos em 30 dias"),
    "Sin ver": ("Unseen", "Non vues", "Ungesehen", "Por ver"),
    "Más flojo": ("Weakest", "Point faible", "Am schwächsten", "Mais fraco"),
})

_TROZOS = ["Faltan datos todavía.", "Reforzar falladas (7 días)", "Ver falladas", "Más flojo: ", "Examen el ",
           "nuevas hoy", "repasos pendientes", "sin ver", "aciertos 30 días", "visto", "consolidadas", "consolidado",
           "jóvenes", "aprendiendo", "vistas · aciertos en repasos", "media por día estudiado", "días estudiados",
           "racha actual", "mejor racha", "Actividad"]
_DIAS = {"es": "LMXJVSD", "en": "MTWTFSS", "fr": "LMMJVSD", "de": "MDMDFSS", "pt": "STQQSSD"}


def idioma():
    try:
        from aqt import mw
        if mw is None:  # outside the Anki application, as in the tests
            return "es"
        elegido = ((mw.col and mw.col.get_config("panelAjustes", None)) or {}).get("idioma", "auto")
        if elegido == "auto":
            import anki.lang
            elegido = anki.lang.current_lang[:2]
    except ImportError:
        return "es"
    return elegido if elegido == "es" or elegido in _ORDEN else "en"


def dias_semana():
    return _DIAS[idioma()]


def tr(texto):
    lang = idioma()
    if lang == "es":
        return texto
    i = _ORDEN.index(lang)
    if texto in T:
        return T[texto][i]
    for trozo in sorted(_TROZOS, key=len, reverse=True):
        texto = texto.replace(trozo, T[trozo][i])
    return texto
