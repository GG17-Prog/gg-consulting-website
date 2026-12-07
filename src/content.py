# Inhalte der Webseite in drei Sprachen. Deutsch ist die Hauptsprache.
# Texte hier ändern, dann `python3 src/build.py` ausführen.

TABS = ["start", "leistungen", "werdegang", "projekte", "events", "kontakt"]

DE = {
    "lang": "de", "locale": "de_DE", "path": "/",
    "meta_title": "GG Strategic Partners | Lieferanten-Audit Tunesien",
    "meta_desc": "Ihr Auge vor Ort in Tunesien: Lieferanten-Audits, Ursachenanalyse und Maßnahmenverfolgung für deutsche Unternehmen. Berichte auf Deutsch, Einsatz landesweit.",
    "tabs": ["Start", "Leistungen", "Werdegang", "Projekte", "Events", "Kontakt"],
    "cta": "Audit anfragen",
    "skip": "Zum Inhalt",

    "hero_kicker": "Qualität und Lieferanten in Tunesien",
    "hero_h1": "Ihr Auge vor Ort in Tunesien.",
    "hero_sub": "Lieferanten-Audits, Ursachenanalyse und Verfolgung der Korrekturmaßnahmen für deutsche Unternehmen. Deutschsprachig, kosteneffizient und fachlich ausgerüstet.",
    "btn_primary": "Audit anfragen",
    "btn_secondary": "Leistungen ansehen",
    "facts": [("10+", "Jahre deutsche Industrie"), ("4", "Sprachen: DE, FR, AR, EN"), ("100 %", "Einsatz in ganz Tunesien")],

    "problem_h": "Wiederholte Probleme an Montagelinien? Ihre Qualitäts-KPIs sinken?",
    "problem_p": "Dann sind wir die Richtigen. Wir sind für Sie vor Ort, finden die Ursache, setzen einen Maßnahmenplan auf und weisen die Wirksamkeit nach.",

    "benefits_h": "Was Sie von uns bekommen",
    "benefits": [
        ("Vor Ort, landesweit", "Kurzfristiger Einsatz bei Ihren Lieferanten in allen Regionen Tunesiens."),
        ("Kosteneffizient", "Ihr Auge vor Ort zu deutlich geringeren Kosten als Reisen aus Deutschland."),
        ("Messbare Ergebnisse", "Weniger Kosten, höhere Effizienz, sinkende ppm."),
        ("Wirksamkeit statt Papier", "Wir prüfen, ob Korrekturmaßnahmen umgesetzt sind und wirken."),
        ("Best Practice", "Erfahrung aus vielen Werken, direkt übertragbar auf Ihren Lieferanten."),
        ("Klare Kommunikation", "Berichte und Meetings auf Deutsch, vor Ort auf Französisch und Arabisch."),
    ],
    "expertise_h": "Fachkompetenz in der Fertigung",
    "expertise": ["Montage", "Crimpen", "Ultraschallschweißen", "Kabelsatz-Fertigung", "Prozess- und Lieferantenaudits", "Root-Cause-Analyse", "QRQC", "KUKA-Robotik"],
    "expertise_note": "Wir kennen den gesamten Workflow, vom Wareneingang bis zur Endprüfung.",
    "quote": "Wir liefern nicht nur Informationen, sondern konkrete Optimierungsvorschläge, basierend auf Erfahrung und Best Practice aus verschiedenen Werken.",
    "quote_src": "Ghassen Ghodhbani, Gründer",

    "svc_h": "Leistungen",
    "svc_intro": "Klar abgegrenzt, vor Ort erbracht, auf Deutsch berichtet.",
    "services": [
        ("Kernleistung", "Lieferanten-Audit und Lieferantenbetreuung",
         "Wir sind Ihr Qualitätsingenieur in Tunesien, ohne dass Sie einen einstellen müssen.",
         ["Prozess- und Lieferantenaudits vor Ort", "Root-Cause-Analyse mit systematischen Methoden (8D, Ishikawa, 5 Why)",
          "Prüfung: Wurden die Korrekturmaßnahmen umgesetzt?", "Wirksamkeitsprüfung der Korrekturmaßnahmen",
          "Roadmap und Begleitung der Umsetzung", "Bericht auf Deutsch nach jedem Einsatz"]),
        ("Bei Eskalation", "Krisen- und Eskalationsunterstützung",
         "Schnelle Präsenz, wenn ein Serienfehler Ihre Lieferkette gefährdet.",
         ["QRQC: schnelle Reaktion direkt an der Linie", "Fehlereingrenzung und Isolierung bei Serienfehlern", "Koordination von Sofortmaßnahmen im Werk",
          "Wiederaufbau der Kommunikation zwischen Werk und Kunde", "Tägliche Statusmeldung bis zur Stabilisierung"]),
        ("Auf Anfrage", "Anlauf- und Qualitätsunterstützung",
         "Verstärkung für Anläufe, Erweiterungen und kritische Projektphasen.",
         ["Bereitstellung von 2 bis 3 Fachingenieuren", "Qualitätsabsicherung neuer Linien und Prozesse",
          "Schwerpunkt Montage, Crimpen, Ultraschallschweißen", "Einarbeitung des lokalen Teams"]),
    ],
    "process_h": "So arbeiten wir",
    "process": [
        ("Briefing", "Kurzes Gespräch zu Lieferant, Problem und Ziel."),
        ("Einsatz vor Ort", "Audit oder Analyse direkt im Werk."),
        ("Ursache", "Systematische Root-Cause-Analyse."),
        ("Maßnahmenplan", "Roadmap mit Verantwortlichen und Terminen."),
        ("Wirksamkeit", "Nachprüfung und Bericht auf Deutsch."),
    ],
    "conf_h": "Vertraulichkeit",
    "conf_p": "Alle Informationen, Daten und Befunde behandeln wir vertraulich. Auf Wunsch arbeiten wir mit Geheimhaltungsvereinbarung (NDA). Berichte gehen ausschließlich an den Auftraggeber.",
    "price_note": "Festpreis nach kostenlosem Erstgespräch.",

    "bg_h": "Werdegang",
    "bg_intro": "Vom Fachabitur in Tunesien über das Elektrotechnikstudium in Deutschland bis zur QM-Leitung in der Automobilzulieferindustrie. Ich kenne beide Seiten: die Erwartungen deutscher Kunden und die Realität im tunesischen Werk.",
    "timeline": [
        ("Tunesien", "Fachabitur", "Technische Grundlage und der Entschluss, in Deutschland zu studieren."),
        ("Deutschland", "Studium Elektrotechnik, Schwerpunkt Automatisierung", "Technische Hochschule Mittelhessen. Diplomarbeit zur Wiederholgenauigkeit mit messtechnischer Analyse."),
        ("2014 bis 2016", "Deutsche Telekom, Frankfurt", "Promotion und technische Unterstützung neben dem Studium. Früher Kontakt mit Premiumkunden."),
        ("2017 bis 2019", "Preccon Robotics, Bayreuth", "KUKA-Roboterentwicklung: Roboteranwendungen und Automatisierung für namhafte deutsche Automobilhersteller und Zulieferer."),
        ("bis 2025", "LEONI Tunesien, QM-Leitung", "Kundenqualität für deutsche Premium-OEMs. Lieferantenaudits, Eskalationen, Kundenaudits."),
        ("2026", "Gründung GG Strategic Partners", "Erfahrung aus deutscher Industrie und tunesischen Werken als Dienstleistung für deutsche Unternehmen."),
    ],
    "audit_h": "Audit-Erfahrung von beiden Seiten",
    "audits": [
        ("Als Auditor", "Lieferanten- und Prozessaudits, darunter Auslandsaudits bei internationalen Automotive-Zulieferern."),
        ("Als Auditierter", "Zahlreiche interne und externe Audits als QM-Leiter, inklusive Kundenaudits deutscher OEMs."),
    ],
    "str_h": "Schwerpunkte",
    "strengths": [
        ("Starke Koordination", "Kommunikationswege optimieren, Meetings in vier Sprachen führen."),
        ("Entscheidungsstärke", "Klare Entscheidungen auf Basis von Daten und Ursachen."),
        ("Fehlereingrenzung", "Schnelle Isolierung bei Serienfehlern."),
        ("Krisenerfahrung", "Wiederaufbau der Kommunikation zwischen Werk und Kunde."),
    ],

    "proj_h": "Projekte",
    "proj_intro": "Neben der Beratung entwickeln wir Werkzeuge zur Fehlervermeidung.",
    "projects": [
        ("Aktiv", "ML-basierte Fehlererkennung", "Software zur automatischen Erkennung von Fertigungsfehlern mit maschinellem Lernen. Ziel: Fehler vermeiden, bevor sie beim Kunden ankommen."),
        ("Weiterentwicklung", "Systematische Messanalyse", "Weiterentwicklung der Diplomarbeit zur Wiederholgenauigkeit: Diagramme, systematische Analyse und Messverfahren für die Praxis."),
    ],
    "gallery_h": "Arbeitsfelder",
    "img_caps": ['Montage und Kabelsatz-Fertigung', 'Robotik und Automatisierung'],
    "gallery": ["KUKA-Roboterentwicklung", "IMS-Entwicklung", "Analysen und Präsentationen", "Fehlervermeidung", "Auslandsaudits", "Crimp-Analyse", "Software und Tools"],

    "ev_h": "Foren, Messen, Events",
    "ev_intro": "Persönlicher Austausch schafft Vertrauen. Sie treffen uns auf Branchenforen, Messen und Netzwerkveranstaltungen in Deutschland und Tunesien.",
    "ev_cols": [("Foren", "Fachforen zu Qualität, Lieferketten und Nearshoring."),
                ("Messen", "Unter anderem Messe Stuttgart."),
                ("Events", "Netzwerkveranstaltungen der deutsch-tunesischen Wirtschaft.")],
    "ev_note": "Sie sind auf einer Messe und möchten uns treffen? Schreiben Sie uns.",

    "ct_h": "Kontakt",
    "ct_intro": "Beschreiben Sie kurz Ihren Lieferanten und Ihr Problem. Sie erhalten innerhalb von 24 Stunden eine Antwort.",
    "f_name": "Name", "f_company": "Unternehmen", "f_email": "E-Mail", "f_phone": "Telefon (optional)",
    "f_topic": "Thema", "f_msg": "Nachricht", "f_choose": "Bitte wählen",
    "topics": ["Lieferanten-Audit", "Lieferantenbetreuung", "Eskalation / Serienfehler", "Anlaufunterstützung", "Anderes"],
    "f_msg_ph": "Lieferant, Standort, Problem, gewünschter Zeitraum",
    "f_submit": "Anfrage senden",
    "f_subject": "Neue Anfrage – GG Strategic Partners (DE)",
    "f_privacy": "Ihre Angaben werden nur zur Bearbeitung Ihrer Anfrage verwendet.",
    "side": [("Einsatzgebiet", "Ganz Tunesien"), ("Sprachen", "Deutsch, Französisch, Arabisch, Englisch"),
             ("Erstgespräch", "Kostenlos und unverbindlich"), ("Vertraulichkeit", "NDA auf Wunsch")],
    "footer": "Lieferanten-Audits und Qualitätsunterstützung in Tunesien.",
    "success_h": "Vielen Dank für Ihre Anfrage.",
    "success_p": "Wir melden uns innerhalb von 24 Stunden.",
    "success_back": "Zurück zur Startseite",
}

EN = {
    "lang": "en", "locale": "en_GB", "path": "/en/",
    "meta_title": "GG Strategic Partners | Supplier Audits Tunisia",
    "meta_desc": "Your eyes on the ground in Tunisia: supplier audits, root cause analysis and corrective action follow-up for German and European companies.",
    "tabs": ["Home", "Services", "Background", "Projects", "Events", "Contact"],
    "cta": "Request an audit",
    "skip": "Skip to content",

    "hero_kicker": "Quality and suppliers in Tunisia",
    "hero_h1": "Your eyes on the ground in Tunisia.",
    "hero_sub": "Supplier audits, root cause analysis and corrective action follow-up for German and European companies. German-speaking, cost-efficient and technically equipped.",
    "btn_primary": "Request an audit",
    "btn_secondary": "View services",
    "facts": [("10+", "years in German industry"), ("4", "languages: DE, FR, AR, EN"), ("100 %", "coverage across Tunisia")],

    "problem_h": "Recurring problems on assembly lines? Quality KPIs dropping?",
    "problem_p": "Then we are the right partner. We go on site, find the root cause, set up an action plan and verify its effectiveness.",

    "benefits_h": "What you get",
    "benefits": [
        ("On site, nationwide", "Short-notice visits to your suppliers in every region of Tunisia."),
        ("Cost-efficient", "Your eyes on the ground at a fraction of the cost of travel from Europe."),
        ("Measurable results", "Lower costs, higher efficiency, falling ppm."),
        ("Effectiveness, not paperwork", "We verify that corrective actions are implemented and work."),
        ("Best practice", "Experience from many plants, transferred to your supplier."),
        ("Clear communication", "Reports and meetings in German or English, French and Arabic on site."),
    ],
    "expertise_h": "Manufacturing expertise",
    "expertise": ["Assembly", "Crimping", "Ultrasonic welding", "Wire harness manufacturing", "Process and supplier audits", "Root cause analysis", "QRQC", "KUKA robotics"],
    "expertise_note": "We know the entire workflow, from goods receipt to final inspection.",
    "quote": "We do not just pass on information. We deliver concrete improvement proposals based on experience and best practice from many plants.",
    "quote_src": "Ghassen Ghodhbani, founder",

    "svc_h": "Services",
    "svc_intro": "Clearly defined, delivered on site, reported in German or English.",
    "services": [
        ("Core service", "Supplier audit and supplier support",
         "Your quality engineer in Tunisia, without having to hire one.",
         ["Process and supplier audits on site", "Root cause analysis with systematic methods (8D, Ishikawa, 5 Why)",
          "Check: have corrective actions been implemented?", "Effectiveness check of corrective actions",
          "Roadmap and implementation support", "Report after every visit"]),
        ("In escalation", "Crisis and escalation support",
         "Fast presence when a serial defect threatens your supply chain.",
         ["QRQC: quick response directly at the line", "Containment and isolation of serial defects", "Coordination of immediate actions in the plant",
          "Restoring communication between plant and customer", "Daily status until stabilisation"]),
        ("On request", "Launch and quality support",
         "Extra capacity for launches, expansions and critical project phases.",
         ["2 to 3 specialist engineers available", "Quality assurance for new lines and processes",
          "Focus on assembly, crimping, ultrasonic welding", "Training of the local team"]),
    ],
    "process_h": "How we work",
    "process": [
        ("Briefing", "Short call about supplier, problem and goal."),
        ("On site", "Audit or analysis directly in the plant."),
        ("Root cause", "Systematic root cause analysis."),
        ("Action plan", "Roadmap with owners and deadlines."),
        ("Effectiveness", "Follow-up check and written report."),
    ],
    "conf_h": "Confidentiality",
    "conf_p": "All information, data and findings are treated as confidential. On request we work under a non-disclosure agreement (NDA). Reports go to the client only.",
    "price_note": "Fixed price after a free initial call.",

    "bg_h": "Background",
    "bg_intro": "From a technical high-school diploma in Tunisia and an electrical engineering degree in Germany to heading quality in the automotive supply industry. I know both sides: what German customers expect and how Tunisian plants really work.",
    "timeline": [
        ("Tunisia", "Technical high-school diploma", "Technical foundation and the decision to study in Germany."),
        ("Germany", "Electrical engineering degree, automation", "Technische Hochschule Mittelhessen. Thesis on repeatability with measurement analysis."),
        ("2014 to 2016", "Deutsche Telekom, Frankfurt", "Promotion and technical support alongside studies. Early contact with premium customers."),
        ("2017 to 2019", "Preccon Robotics, Bayreuth", "KUKA robot development: robot applications and automation for leading German carmakers and suppliers."),
        ("until 2025", "LEONI Tunisia, head of quality", "Customer quality for German premium OEMs. Supplier audits, escalations, customer audits."),
        ("2026", "Founding of GG Strategic Partners", "Experience from German industry and Tunisian plants, offered as a service."),
    ],
    "audit_h": "Audit experience from both sides",
    "audits": [
        ("As auditor", "Supplier and process audits, including audits abroad at international automotive suppliers."),
        ("As auditee", "Numerous internal and external audits as head of quality, including German OEM customer audits."),
    ],
    "str_h": "Strengths",
    "strengths": [
        ("Strong coordination", "Streamlined communication, meetings in four languages."),
        ("Decisiveness", "Clear decisions based on data and root causes."),
        ("Defect containment", "Fast isolation of serial defects."),
        ("Crisis experience", "Restoring communication between plant and customer."),
    ],

    "proj_h": "Projects",
    "proj_intro": "Alongside consulting, we develop tools for defect prevention.",
    "projects": [
        ("Active", "ML-based defect detection", "Software that detects manufacturing defects automatically using machine learning. Goal: stop defects before they reach the customer."),
        ("Ongoing", "Systematic measurement analysis", "Further development of the thesis on repeatability: charts, systematic analysis and practical measurement methods."),
    ],
    "gallery_h": "Fields of work",
    "img_caps": ['Assembly and wire harness production', 'Robotics and automation'],
    "gallery": ["KUKA robot development", "IMS development", "Analyses and presentations", "Defect prevention", "Audits abroad", "Crimp analysis", "Software and tools"],

    "ev_h": "Forums, trade fairs, events",
    "ev_intro": "Personal contact builds trust. Meet us at industry forums, trade fairs and networking events in Germany and Tunisia.",
    "ev_cols": [("Forums", "Forums on quality, supply chains and nearshoring."),
                ("Trade fairs", "Including Messe Stuttgart."),
                ("Events", "Networking events of the German-Tunisian business community.")],
    "ev_note": "Attending a trade fair and want to meet? Write to us.",

    "ct_h": "Contact",
    "ct_intro": "Briefly describe your supplier and your problem. You will receive a reply within 24 hours.",
    "f_name": "Name", "f_company": "Company", "f_email": "Email", "f_phone": "Phone (optional)",
    "f_topic": "Topic", "f_msg": "Message", "f_choose": "Please choose",
    "topics": ["Supplier audit", "Supplier support", "Escalation / serial defect", "Launch support", "Other"],
    "f_msg_ph": "Supplier, location, problem, preferred timeframe",
    "f_submit": "Send request",
    "f_subject": "New request – GG Strategic Partners (EN)",
    "f_privacy": "Your details are used only to handle your request.",
    "side": [("Coverage", "All of Tunisia"), ("Languages", "German, French, Arabic, English"),
             ("Initial call", "Free and non-binding"), ("Confidentiality", "NDA on request")],
    "footer": "Supplier audits and quality support in Tunisia.",
    "success_h": "Thank you for your request.",
    "success_p": "We will reply within 24 hours.",
    "success_back": "Back to home page",
}

FR = {
    "lang": "fr", "locale": "fr_FR", "path": "/fr/",
    "meta_title": "GG Strategic Partners | Audit fournisseurs Tunisie",
    "meta_desc": "Vos yeux sur le terrain en Tunisie : audits fournisseurs, analyse des causes racines et suivi des actions correctives pour les entreprises allemandes et européennes.",
    "tabs": ["Accueil", "Services", "Parcours", "Projets", "Événements", "Contact"],
    "cta": "Demander un audit",
    "skip": "Aller au contenu",

    "hero_kicker": "Qualité et fournisseurs en Tunisie",
    "hero_h1": "Vos yeux sur le terrain en Tunisie.",
    "hero_sub": "Audits fournisseurs, analyse des causes racines et suivi des actions correctives pour les entreprises allemandes et européennes. Germanophone, économique et techniquement équipé.",
    "btn_primary": "Demander un audit",
    "btn_secondary": "Voir les services",
    "facts": [("10+", "ans dans l'industrie allemande"), ("4", "langues : DE, FR, AR, EN"), ("100 %", "couverture de la Tunisie")],

    "problem_h": "Problèmes récurrents sur vos lignes d'assemblage ? Vos KPI qualité baissent ?",
    "problem_p": "Alors nous sommes le bon partenaire. Nous intervenons sur site, identifions la cause racine, établissons un plan d'actions et vérifions son efficacité.",

    "benefits_h": "Ce que nous vous apportons",
    "benefits": [
        ("Sur site, partout", "Interventions rapides chez vos fournisseurs dans toutes les régions de Tunisie."),
        ("Économique", "Vos yeux sur le terrain pour une fraction du coût d'un déplacement depuis l'Europe."),
        ("Résultats mesurables", "Coûts en baisse, efficacité en hausse, ppm en baisse."),
        ("Efficacité, pas paperasse", "Nous vérifions que les actions correctives sont mises en place et efficaces."),
        ("Bonnes pratiques", "L'expérience de nombreuses usines, transférée à votre fournisseur."),
        ("Communication claire", "Rapports et réunions en allemand, en français ou en arabe sur site."),
    ],
    "expertise_h": "Expertise en fabrication",
    "expertise": ["Assemblage", "Sertissage", "Soudage par ultrasons", "Fabrication de faisceaux", "Audits process et fournisseurs", "Analyse des causes racines", "QRQC", "Robotique KUKA"],
    "expertise_note": "Nous connaissons l'ensemble du flux, de la réception à l'inspection finale.",
    "quote": "Nous ne transmettons pas seulement des informations. Nous apportons des propositions d'amélioration concrètes, fondées sur l'expérience et les bonnes pratiques de nombreuses usines.",
    "quote_src": "Ghassen Ghodhbani, fondateur",

    "svc_h": "Services",
    "svc_intro": "Clairement définis, réalisés sur site, rapportés en allemand ou en français.",
    "services": [
        ("Service principal", "Audit et suivi fournisseurs",
         "Votre ingénieur qualité en Tunisie, sans avoir à en recruter un.",
         ["Audits process et fournisseurs sur site", "Analyse des causes racines avec des méthodes systématiques (8D, Ishikawa, 5 Pourquoi)",
          "Vérification : les actions correctives sont-elles mises en place ?", "Vérification de l'efficacité des actions correctives",
          "Feuille de route et accompagnement de la mise en œuvre", "Rapport après chaque intervention"]),
        ("En cas d'escalade", "Support crise et escalade",
         "Présence rapide lorsqu'un défaut série menace votre chaîne d'approvisionnement.",
         ["QRQC : réaction rapide directement sur la ligne", "Confinement et isolement des défauts série", "Coordination des actions immédiates en usine",
          "Rétablissement de la communication entre usine et client", "Point quotidien jusqu'à la stabilisation"]),
        ("Sur demande", "Support démarrage et qualité",
         "Renfort pour les démarrages, extensions et phases critiques.",
         ["Mise à disposition de 2 à 3 ingénieurs spécialisés", "Assurance qualité des nouvelles lignes et process",
          "Spécialité assemblage, sertissage, soudage par ultrasons", "Formation de l'équipe locale"]),
    ],
    "process_h": "Notre démarche",
    "process": [
        ("Briefing", "Échange court sur le fournisseur, le problème et l'objectif."),
        ("Sur site", "Audit ou analyse directement en usine."),
        ("Cause racine", "Analyse systématique des causes."),
        ("Plan d'actions", "Feuille de route avec responsables et délais."),
        ("Efficacité", "Vérification et rapport écrit."),
    ],
    "conf_h": "Confidentialité",
    "conf_p": "Toutes les informations, données et constats sont traités de manière confidentielle. Sur demande, nous travaillons sous accord de confidentialité (NDA). Les rapports sont remis exclusivement au client.",
    "price_note": "Prix forfaitaire après un premier échange gratuit.",

    "bg_h": "Parcours",
    "bg_intro": "Du baccalauréat technique en Tunisie aux études d'électrotechnique en Allemagne, jusqu'à la direction qualité dans l'industrie automobile. Je connais les deux côtés : les attentes des clients allemands et la réalité des usines tunisiennes.",
    "timeline": [
        ("Tunisie", "Baccalauréat technique", "Base technique et décision d'étudier en Allemagne."),
        ("Allemagne", "Études d'électrotechnique, automatisation", "Technische Hochschule Mittelhessen. Mémoire sur la répétabilité avec analyse métrologique."),
        ("2014 à 2016", "Deutsche Telekom, Francfort", "Promotion et support technique en parallèle des études. Premier contact avec une clientèle premium."),
        ("2017 à 2019", "Preccon Robotics, Bayreuth", "Développement robotique KUKA : applications robotiques et automatisation pour de grands constructeurs et équipementiers allemands."),
        ("jusqu'en 2025", "LEONI Tunisie, responsable qualité", "Qualité client pour des constructeurs premium allemands. Audits fournisseurs, escalades, audits clients."),
        ("2026", "Création de GG Strategic Partners", "L'expérience de l'industrie allemande et des usines tunisiennes, au service des entreprises."),
    ],
    "audit_h": "Expérience d'audit des deux côtés",
    "audits": [
        ("En tant qu'auditeur", "Audits fournisseurs et process, dont des audits à l'étranger chez des équipementiers automobiles internationaux."),
        ("En tant qu'audité", "De nombreux audits internes et externes en tant que responsable qualité, dont des audits clients de constructeurs allemands."),
    ],
    "str_h": "Points forts",
    "strengths": [
        ("Coordination", "Communication optimisée, réunions en quatre langues."),
        ("Décision", "Décisions claires fondées sur les données et les causes."),
        ("Confinement", "Isolement rapide des défauts série."),
        ("Gestion de crise", "Rétablissement de la communication entre usine et client."),
    ],

    "proj_h": "Projets",
    "proj_intro": "En plus du conseil, nous développons des outils de prévention des défauts.",
    "projects": [
        ("Actif", "Détection de défauts par ML", "Logiciel de détection automatique des défauts de fabrication par apprentissage automatique. Objectif : arrêter les défauts avant qu'ils n'atteignent le client."),
        ("En cours", "Analyse de mesure systématique", "Prolongement du mémoire sur la répétabilité : diagrammes, analyse systématique et méthodes de mesure pour la pratique."),
    ],
    "gallery_h": "Domaines d'activité",
    "img_caps": ['Assemblage et fabrication de faisceaux', 'Robotique et automatisation'],
    "gallery": ["Développement robotique KUKA", "Développement IMS", "Analyses et présentations", "Prévention des défauts", "Audits à l'étranger", "Analyse de sertissage", "Logiciels et outils"],

    "ev_h": "Forums, salons, événements",
    "ev_intro": "Le contact personnel crée la confiance. Rencontrez-nous lors de forums, salons et événements de réseautage en Allemagne et en Tunisie.",
    "ev_cols": [("Forums", "Forums sur la qualité, les chaînes d'approvisionnement et le nearshoring."),
                ("Salons", "Notamment Messe Stuttgart."),
                ("Événements", "Événements de la communauté d'affaires germano-tunisienne.")],
    "ev_note": "Vous êtes sur un salon et souhaitez nous rencontrer ? Écrivez-nous.",

    "ct_h": "Contact",
    "ct_intro": "Décrivez brièvement votre fournisseur et votre problème. Vous recevrez une réponse sous 24 heures.",
    "f_name": "Nom", "f_company": "Entreprise", "f_email": "E-mail", "f_phone": "Téléphone (facultatif)",
    "f_topic": "Sujet", "f_msg": "Message", "f_choose": "Veuillez choisir",
    "topics": ["Audit fournisseur", "Suivi fournisseur", "Escalade / défaut série", "Support démarrage", "Autre"],
    "f_msg_ph": "Fournisseur, site, problème, délai souhaité",
    "f_submit": "Envoyer la demande",
    "f_subject": "Nouvelle demande – GG Strategic Partners (FR)",
    "f_privacy": "Vos données sont utilisées uniquement pour traiter votre demande.",
    "side": [("Zone d'intervention", "Toute la Tunisie"), ("Langues", "Allemand, français, arabe, anglais"),
             ("Premier échange", "Gratuit et sans engagement"), ("Confidentialité", "NDA sur demande")],
    "footer": "Audits fournisseurs et support qualité en Tunisie.",
    "success_h": "Merci pour votre demande.",
    "success_p": "Nous vous répondrons sous 24 heures.",
    "success_back": "Retour à l'accueil",
}

LANGS = [DE, EN, FR]


# ---------- Werdegang (ausführlich, aus Lebenslauf) ----------
DE.update({
    "bg_h": "Werdegang",
    "bg_name": "Ghassen Ghodhbani",
    "bg_headline": "Gründer · B.Eng. Automatisierungstechnik (THM) · über 10 Jahre deutsche Industrie und Automotive-Qualität",
    "bg_intro": "Ich habe in Deutschland studiert und gearbeitet und danach fünf Jahre die Qualität in einem der größten Automotive-Werke Tunesiens mitverantwortet. Ich weiß, was ein deutscher Qualitätsleiter von seinem Lieferanten erwartet, und ich weiß, wie es in einem tunesischen Werk wirklich läuft.",
    "bg_intro2": "Genau diese Verbindung nutze ich für Sie: Ich spreche die Sprache Ihrer Zentrale und die Sprache der Linie. Probleme werden vor Ort verstanden, sauber analysiert und auf Deutsch berichtet.",
    "bg_stats": [("5 Jahre", "Automotive-Qualität bei LEONI Tunesien"), ("3 Jahre", "Robotik-Software in Deutschland"),
                 ("100 %", "Studium auf Deutsch, in Deutschland"), ("4", "Sprachen: DE, FR, AR, EN")],
    "tl_h": "Stationen",
    "timeline": [
        ("seit 02/2026 · Tunesien", "Gründer", "GG Strategic Partners",
         ["Lieferanten-Audits und Lieferantenbetreuung für deutsche Unternehmen in Tunesien",
          "Entwicklung einer ML-basierten Software zur Fehlererkennung"], ["Lieferanten-Audit", "Machine Learning"]),
        ("03/2023 bis 11/2025 · Tunesien", "Quality Assurance Manager", "LEONI Tunisia",
         ["Aufbau und Weiterentwicklung des QM-Systems nach ISO 9001 im IATF-16949-Umfeld",
          "Steuerung von Kunden-, Zertifizierungs- und internen Audits",
          "KPI-Verantwortung: ppm, Non-Quality-Kosten, Reklamationsquote",
          "Lieferantenaudits, auch im Ausland; ML-gestützte Fehlererkennung in der Fertigung"],
         ["ISO 9001", "IATF 16949", "Audits", "KPI"]),
        ("11/2020 bis 03/2023 · Tunesien", "Expert Quality Customer Interface", "LEONI Tunisia",
         ["Direkte Kundenschnittstelle zu deutschen Premium-OEMs, auf Deutsch, Englisch und Französisch",
          "Bearbeitung und Moderation von 8D-Reports und CAPA-Maßnahmen",
          "Eskalationsmanagement zwischen Werk und deutschen Zentralen",
          "Qualitätsgespräche mit Tier-1-Kunden auf Managementebene"],
         ["8D", "CAPA", "Eskalation"]),
        ("01/2017 bis 09/2019 · Bayreuth", "Software Developer Robotik", "Preccon Robotics GmbH",
         ["KUKA-Roboterentwicklung: Programmierung und Inbetriebnahme von Roboteranwendungen",
          "Industrielle Automatisierungssoftware und Industrie-4.0-Konzepte",
          "Projekte für namhafte deutsche Automobilhersteller und Zulieferer"],
         ["KUKA", "Automatisierung", "Industrie 4.0"]),
        ("04/2014 bis 12/2016 · Frankfurt am Main", "Promotion und technischer Support", "Deutsche Telekom",
         ["Kundenberatung und technische Unterstützung neben dem Studium",
          "Früher, direkter Kontakt mit anspruchsvollen Premiumkunden"], ["Kundenkommunikation"]),
        ("Studium · Gießen", "Bachelor of Engineering, Automatisierungstechnik", "Technische Hochschule Mittelhessen (THM)",
         ["Studium vollständig auf Deutsch in Deutschland",
          "Schwerpunkte: Regelungstechnik, Robotik, industrielle Software",
          "Abschlussarbeit zur Wiederholgenauigkeit mit messtechnischer Analyse"], ["Regelungstechnik", "Robotik", "Messtechnik"]),
        ("Tunesien", "Fachabitur, Technik", "",
         ["Technische Grundlage und der Entschluss, in Deutschland zu studieren"], []),
    ],
    "meth_h": "Methoden und Standards",
    "methods": ["ISO 9001", "IATF 16949", "Prozessaudit (VDA-6.3-Methodik)", "8D", "CAPA", "FMEA", "QRQC", "Ishikawa / 5 Why", "KPI / ppm", "Python / Machine Learning"],
    "bg_cta": "Sie möchten wissen, ob ich zu Ihrem Lieferantenproblem passe? Schreiben Sie mir.",
})

EN.update({
    "bg_h": "Background",
    "bg_name": "Ghassen Ghodhbani",
    "bg_headline": "Founder · B.Eng. Automation Engineering (THM, Germany) · 10+ years in German industry and automotive quality",
    "bg_intro": "I studied and worked in Germany, then spent five years co-leading quality in one of Tunisia's largest automotive plants. I know what a German head of quality expects from a supplier, and I know how a Tunisian plant really works.",
    "bg_intro2": "That is exactly what I bring to you: I speak the language of your headquarters and the language of the line. Problems are understood on site, analysed properly and reported clearly.",
    "bg_stats": [("5 years", "automotive quality at LEONI Tunisia"), ("3 years", "robotics software in Germany"),
                 ("100 %", "degree in German, in Germany"), ("4", "languages: DE, FR, AR, EN")],
    "tl_h": "Career",
    "timeline": [
        ("since 02/2026 · Tunisia", "Founder", "GG Strategic Partners",
         ["Supplier audits and supplier support for German and European companies in Tunisia",
          "Development of ML-based defect detection software"], ["Supplier audit", "Machine learning"]),
        ("03/2023 to 11/2025 · Tunisia", "Quality Assurance Manager", "LEONI Tunisia",
         ["Built and developed the ISO 9001 quality system in an IATF 16949 environment",
          "Managed customer, certification and internal audits",
          "KPI responsibility: ppm, cost of non-quality, complaint rate",
          "Supplier audits, including abroad; ML-supported defect detection in production"],
         ["ISO 9001", "IATF 16949", "Audits", "KPI"]),
        ("11/2020 to 03/2023 · Tunisia", "Expert Quality Customer Interface", "LEONI Tunisia",
         ["Direct customer interface to German premium OEMs, in German, English and French",
          "Handling and moderation of 8D reports and CAPA actions",
          "Escalation management between plant and German headquarters",
          "Quality reviews with tier-1 customers at management level"],
         ["8D", "CAPA", "Escalation"]),
        ("01/2017 to 09/2019 · Bayreuth, Germany", "Robotics Software Developer", "Preccon Robotics GmbH",
         ["KUKA robot development: programming and commissioning of robot applications",
          "Industrial automation software and Industry 4.0 concepts",
          "Projects for leading German carmakers and suppliers"],
         ["KUKA", "Automation", "Industry 4.0"]),
        ("04/2014 to 12/2016 · Frankfurt, Germany", "Promotion and technical support", "Deutsche Telekom",
         ["Customer advice and technical support alongside studies",
          "Early, direct contact with demanding premium customers"], ["Customer communication"]),
        ("Studies · Giessen, Germany", "Bachelor of Engineering, Automation Engineering", "Technische Hochschule Mittelhessen (THM)",
         ["Degree completed entirely in German, in Germany",
          "Focus: control engineering, robotics, industrial software",
          "Thesis on repeatability with measurement analysis"], ["Control engineering", "Robotics", "Metrology"]),
        ("Tunisia", "Technical high-school diploma", "",
         ["Technical foundation and the decision to study in Germany"], []),
    ],
    "meth_h": "Methods and standards",
    "methods": ["ISO 9001", "IATF 16949", "Process audit (VDA 6.3 method)", "8D", "CAPA", "FMEA", "QRQC", "Ishikawa / 5 Why", "KPI / ppm", "Python / machine learning"],
    "bg_cta": "Want to know whether I am the right fit for your supplier issue? Write to me.",
})

FR.update({
    "bg_h": "Parcours",
    "bg_name": "Ghassen Ghodhbani",
    "bg_headline": "Fondateur · Bachelor of Engineering en automatisation (THM, Allemagne) · plus de 10 ans dans l'industrie allemande et la qualité automobile",
    "bg_intro": "J'ai étudié et travaillé en Allemagne, puis co-dirigé pendant cinq ans la qualité dans l'une des plus grandes usines automobiles de Tunisie. Je sais ce qu'un responsable qualité allemand attend de son fournisseur, et je sais comment fonctionne réellement une usine tunisienne.",
    "bg_intro2": "C'est ce lien que je mets à votre service : je parle la langue de votre siège et celle de la ligne. Les problèmes sont compris sur site, analysés avec rigueur et rapportés clairement.",
    "bg_stats": [("5 ans", "qualité automobile chez LEONI Tunisie"), ("3 ans", "logiciel robotique en Allemagne"),
                 ("100 %", "études en allemand, en Allemagne"), ("4", "langues : DE, FR, AR, EN")],
    "tl_h": "Étapes",
    "timeline": [
        ("depuis 02/2026 · Tunisie", "Fondateur", "GG Strategic Partners",
         ["Audits et suivi fournisseurs pour les entreprises allemandes et européennes en Tunisie",
          "Développement d'un logiciel de détection de défauts par apprentissage automatique"], ["Audit fournisseur", "Machine learning"]),
        ("03/2023 à 11/2025 · Tunisie", "Quality Assurance Manager", "LEONI Tunisia",
         ["Mise en place et évolution du système qualité ISO 9001 dans un environnement IATF 16949",
          "Pilotage des audits clients, de certification et internes",
          "Responsabilité KPI : ppm, coûts de non-qualité, taux de réclamation",
          "Audits fournisseurs, y compris à l'étranger ; détection de défauts assistée par ML"],
         ["ISO 9001", "IATF 16949", "Audits", "KPI"]),
        ("11/2020 à 03/2023 · Tunisie", "Expert Quality Customer Interface", "LEONI Tunisia",
         ["Interface directe avec des constructeurs premium allemands, en allemand, anglais et français",
          "Traitement et animation des rapports 8D et des actions CAPA",
          "Gestion des escalades entre usine et sièges allemands",
          "Revues qualité avec des clients de rang 1 au niveau management"],
         ["8D", "CAPA", "Escalade"]),
        ("01/2017 à 09/2019 · Bayreuth, Allemagne", "Développeur logiciel robotique", "Preccon Robotics GmbH",
         ["Développement robotique KUKA : programmation et mise en service d'applications robotiques",
          "Logiciels d'automatisation industrielle et concepts Industrie 4.0",
          "Projets pour de grands constructeurs et équipementiers allemands"],
         ["KUKA", "Automatisation", "Industrie 4.0"]),
        ("04/2014 à 12/2016 · Francfort, Allemagne", "Promotion et support technique", "Deutsche Telekom",
         ["Conseil client et support technique en parallèle des études",
          "Premier contact direct avec une clientèle premium exigeante"], ["Communication client"]),
        ("Études · Giessen, Allemagne", "Bachelor of Engineering en automatisation", "Technische Hochschule Mittelhessen (THM)",
         ["Études entièrement en allemand, en Allemagne",
          "Spécialités : automatique, robotique, logiciels industriels",
          "Mémoire sur la répétabilité avec analyse métrologique"], ["Automatique", "Robotique", "Métrologie"]),
        ("Tunisie", "Baccalauréat technique", "",
         ["Base technique et décision d'étudier en Allemagne"], []),
    ],
    "meth_h": "Méthodes et normes",
    "methods": ["ISO 9001", "IATF 16949", "Audit process (méthode VDA 6.3)", "8D", "CAPA", "AMDEC", "QRQC", "Ishikawa / 5 Pourquoi", "KPI / ppm", "Python / machine learning"],
    "bg_cta": "Vous voulez savoir si mon profil correspond à votre problème fournisseur ? Écrivez-moi.",
})


# ---------- Mehrwert, Vertraulichkeit/Referenzen, Rechtliches ----------
DE.update({
    "va_h": "Ihr Mehrwert",
    "va_lead": "Ich kenne beide Seiten: die Erwartungen einer deutschen Qualitätszentrale und die Realität im tunesischen Werk.",
    "va": [("Deutsche Erwartung", "Studium und Berufsjahre in Deutschland. Ich weiß, was Ihre Zentrale von einem Lieferanten erwartet, und berichte so, wie Sie es gewohnt sind."),
           ("Tunesische Werksrealität", "Fünf Jahre Qualitätsverantwortung in einem großen Automotive-Werk. Ich verstehe Abläufe, Menschen und Sprache an der Linie."),
           ("Ergebnis für Sie", "Probleme werden schneller verstanden, Maßnahmen greifen, und Sie sparen Reisen, Zeit und Eskalationen.")],
    "conf_p": "Alle Informationen, Daten und Befunde behandeln wir vertraulich. Auf Wunsch arbeiten wir mit Geheimhaltungsvereinbarung (NDA). Berichte gehen ausschließlich an den Auftraggeber.",
    "conf_p2": "Diese Diskretion ist gelebte Praxis: Über Jahre habe ich mit hoch angesehenen deutschen Premium-OEMs und Tier-1-Zulieferern zusammengearbeitet und mir dort einen sehr guten Ruf erarbeitet. Deshalb nennen wir keine Kundennamen öffentlich. Referenzen erhalten Sie gern auf Anfrage.",
    "legal_link": "Impressum", "privacy_link": "Datenschutz", "legal_path": "/impressum.html",
    "legal_title": "Impressum und Datenschutz",
    "imp_h": "Impressum",
    "imp": [("Anbieter", "Ghassen Ghodhbani, GG Strategic Partners (Unternehmen in Gründung, künftig GG Strategic Partners SUARL)"),
            ("Anschrift", "29, Rue Abou Oubaida Ibn El Jarrah, El Mourouj, Ben Arous, Tunesien"),
            ("Kontakt", "E-Mail: ghodhbani.info@gmail.com · Telefon: +216 51 446 821"),
            ("Registereintrag", "Registre National des Entreprises (RNE), Tunesien: Identifiant unique folgt nach Eintragung"),
            ("Verantwortlich für den Inhalt", "Ghassen Ghodhbani, Anschrift wie oben")],
    "imp_note": "Haftung für Links: Für Inhalte externer Seiten sind ausschließlich deren Betreiber verantwortlich.",
    "dp_h": "Datenschutz",
    "dp": [("Verantwortlicher", "Ghassen Ghodhbani, GG Strategic Partners, Anschrift und Kontakt siehe Impressum."),
           ("Hosting", "Diese Webseite wird bei Netlify, Inc. (USA) gehostet. Beim Aufruf verarbeitet Netlify technisch notwendige Daten wie IP-Adresse, Datum, Uhrzeit und aufgerufene Seite, um die Seite auszuliefern und abzusichern."),
           ("Kontaktformular", "Wenn Sie uns über das Formular schreiben, speichern wir Ihre Angaben (Name, Unternehmen, E-Mail, Telefon, Nachricht) über Netlify Forms und erhalten sie per E-Mail. Wir nutzen sie ausschließlich zur Bearbeitung Ihrer Anfrage und geben sie nicht an Dritte weiter."),
           ("Bilder", "Einige Bilder werden vom Bilddienst Unsplash geladen. Dabei wird Ihre IP-Adresse an Unsplash übermittelt."),
           ("Keine Cookies, kein Tracking", "Wir setzen keine Cookies, keine Analyse-Werkzeuge und keine Werbe-Tracker ein."),
           ("Speicherdauer", "Anfragen löschen wir, sobald sie abschließend bearbeitet sind und keine gesetzlichen Aufbewahrungspflichten bestehen."),
           ("Ihre Rechte", "Sie können jederzeit Auskunft über Ihre gespeicherten Daten verlangen sowie deren Berichtigung oder Löschung. Schreiben Sie dazu an die im Impressum genannte Adresse. Es gelten das tunesische Datenschutzgesetz (Loi organique n° 2004-63) und, soweit anwendbar, die EU-Datenschutz-Grundverordnung.")],
    "dp_date": "Stand: Dezember 2026",
    "back": "Zurück zur Startseite",
})
EN.update({
    "va_h": "Your added value",
    "va_lead": "I know both sides: the expectations of a German quality headquarters and the reality of a Tunisian plant.",
    "va": [("German expectations", "Studies and years of work in Germany. I know what your headquarters expects from a supplier and report the way you are used to."),
           ("Tunisian plant reality", "Five years of quality responsibility in a large automotive plant. I understand the processes, the people and the language on the line."),
           ("Result for you", "Problems are understood faster, actions take effect, and you save travel, time and escalations.")],
    "conf_p2": "This discretion is a long-standing practice: over many years I have worked with highly regarded German premium OEMs and tier-1 suppliers and built an excellent reputation with them. That is why we never name clients publicly. References are available on request.",
    "legal_link": "Legal notice", "privacy_link": "Privacy", "legal_path": "/en/legal.html",
    "legal_title": "Legal notice and privacy",
    "imp_h": "Legal notice",
    "imp": [("Provider", "Ghassen Ghodhbani, GG Strategic Partners (company in formation, future GG Strategic Partners SUARL)"),
            ("Address", "29, Rue Abou Oubaida Ibn El Jarrah, El Mourouj, Ben Arous, Tunisia"),
            ("Contact", "Email: ghodhbani.info@gmail.com · Phone: +216 51 446 821"),
            ("Registration", "Registre National des Entreprises (RNE), Tunisia: unique identifier to follow after registration"),
            ("Responsible for content", "Ghassen Ghodhbani, address as above")],
    "imp_note": "Links: the operators of external sites are solely responsible for their content.",
    "dp_h": "Privacy",
    "dp": [("Controller", "Ghassen Ghodhbani, GG Strategic Partners, see legal notice for address and contact."),
           ("Hosting", "This website is hosted by Netlify, Inc. (USA). When you visit, Netlify processes technically necessary data such as IP address, date, time and page requested in order to deliver and secure the site."),
           ("Contact form", "If you write to us via the form, your details (name, company, email, phone, message) are stored via Netlify Forms and sent to us by email. We use them only to handle your request and do not pass them on."),
           ("Images", "Some images are loaded from the Unsplash image service, which receives your IP address."),
           ("No cookies, no tracking", "We use no cookies, no analytics and no advertising trackers."),
           ("Retention", "We delete requests once they have been fully handled and no legal retention obligations apply."),
           ("Your rights", "You may request access to, correction or deletion of your data at any time by writing to the address in the legal notice. Tunisian data protection law (Organic Law No. 2004-63) and, where applicable, the EU GDPR apply.")],
    "dp_date": "Last updated: December 2026",
    "back": "Back to home page",
})
FR.update({
    "va_h": "Votre valeur ajoutée",
    "va_lead": "Je connais les deux côtés : les attentes d'un siège qualité allemand et la réalité d'une usine tunisienne.",
    "va": [("Les attentes allemandes", "Études et années de travail en Allemagne. Je sais ce que votre siège attend d'un fournisseur et je rapporte comme vous en avez l'habitude."),
           ("La réalité de l'usine tunisienne", "Cinq ans de responsabilité qualité dans une grande usine automobile. Je comprends les process, les équipes et la langue de la ligne."),
           ("Le résultat pour vous", "Les problèmes sont compris plus vite, les actions sont efficaces, et vous économisez déplacements, temps et escalades.")],
    "conf_p2": "Cette discrétion est une pratique de longue date : pendant des années, j'ai travaillé avec des constructeurs premium allemands et des équipementiers de rang 1 très réputés, auprès desquels je me suis construit une excellente réputation. C'est pourquoi nous ne citons jamais de clients publiquement. Références disponibles sur demande.",
    "legal_link": "Mentions légales", "privacy_link": "Confidentialité", "legal_path": "/fr/mentions-legales.html",
    "legal_title": "Mentions légales et confidentialité",
    "imp_h": "Mentions légales",
    "imp": [("Éditeur", "Ghassen Ghodhbani, GG Strategic Partners (société en cours de création, future GG Strategic Partners SUARL)"),
            ("Adresse", "29, Rue Abou Oubaida Ibn El Jarrah, El Mourouj, Ben Arous, Tunisie"),
            ("Contact", "E-mail : ghodhbani.info@gmail.com · Téléphone : +216 51 446 821"),
            ("Immatriculation", "Registre National des Entreprises (RNE), Tunisie : identifiant unique communiqué après immatriculation"),
            ("Responsable de la publication", "Ghassen Ghodhbani, adresse ci-dessus")],
    "imp_note": "Liens : les exploitants des sites externes sont seuls responsables de leur contenu.",
    "dp_h": "Confidentialité",
    "dp": [("Responsable du traitement", "Ghassen Ghodhbani, GG Strategic Partners, adresse et contact dans les mentions légales."),
           ("Hébergement", "Ce site est hébergé par Netlify, Inc. (États-Unis). Lors de votre visite, Netlify traite les données techniquement nécessaires (adresse IP, date, heure, page consultée) pour fournir et sécuriser le site."),
           ("Formulaire de contact", "Si vous nous écrivez via le formulaire, vos données (nom, entreprise, e-mail, téléphone, message) sont enregistrées via Netlify Forms et nous sont transmises par e-mail. Nous les utilisons uniquement pour traiter votre demande et ne les transmettons pas à des tiers."),
           ("Images", "Certaines images sont chargées depuis le service Unsplash, qui reçoit votre adresse IP."),
           ("Pas de cookies, pas de suivi", "Nous n'utilisons ni cookies, ni outils d'analyse, ni traceurs publicitaires."),
           ("Durée de conservation", "Nous supprimons les demandes une fois traitées, sauf obligation légale de conservation."),
           ("Vos droits", "Vous pouvez à tout moment demander l'accès, la rectification ou la suppression de vos données en écrivant à l'adresse indiquée dans les mentions légales. La loi organique n° 2004-63 relative à la protection des données personnelles et, le cas échéant, le RGPD s'appliquent.")],
    "dp_date": "Mise à jour : décembre 2026",
    "back": "Retour à l'accueil",
})
EN["conf_p"] = EN["conf_p"]; FR["conf_p"] = FR["conf_p"]


# ---------- Projekte: Messanalyse ist abgeschlossen ----------
DE["projects"] = [DE["projects"][0], ("Abgeschlossen", "Systematische Messanalyse zur Wiederholgenauigkeit",
    "Projekt aus der Abschlussarbeit und der Zeit bei Preccon Robotics: systematische Analyse der Wiederholgenauigkeit mit eigenen Messverfahren und Diagrammen.")]
EN["projects"] = [EN["projects"][0], ("Completed", "Systematic repeatability measurement analysis",
    "Project from my thesis and my time at Preccon Robotics: systematic analysis of repeatability with dedicated measurement methods and charts.")]
FR["projects"] = [FR["projects"][0], ("Terminé", "Analyse systématique de la répétabilité",
    "Projet issu de mon mémoire et de mon passage chez Preccon Robotics : analyse systématique de la répétabilité avec des méthodes de mesure et des diagrammes dédiés.")]


# ---------- ML-Projekt genauer, Arbeitsfeld Fehleranalyse ----------
DE["projects"][0] = ("Aktiv", "Kabelbaum-QA: ML-basierte Fehlererkennung",
    "Software, die Prüfprotokolle elektrischer Kabelbaum-Prüftische auswertet. Ein Machine-Learning-Modell stuft jeden Prüfling als OK, Risiko oder NOK ein, erkennt wiederkehrende Fehlerbilder wie Unterbrechung, Kurzschluss oder fehlende Komponenten und unterscheidet echte Produktfehler von Prüftisch-Problemen wie verschlissenen Prüfnadeln. Die Software läuft lokal im Werk, ohne Cloud: Ihre Produktionsdaten bleiben im Haus.")
EN["projects"][0] = ("Active", "Wire harness QA: ML-based defect detection",
    "Software that analyses test reports from electrical wire harness test benches. A machine learning model classifies every unit as OK, risk or NOK, detects recurring fault patterns such as opens, shorts or missing components, and separates genuine product defects from test bench issues such as worn test pins. It runs locally in the plant, without the cloud: your production data stays in-house.")
FR["projects"][0] = ("Actif", "QA faisceaux : détection de défauts par ML",
    "Logiciel qui analyse les rapports des bancs de test électrique de faisceaux. Un modèle d'apprentissage automatique classe chaque pièce en OK, risque ou NOK, détecte les défauts récurrents comme les circuits ouverts, courts-circuits ou composants absents, et distingue les vrais défauts produit des problèmes de banc comme des pointes de test usées. Il fonctionne en local dans l'usine, sans cloud : vos données de production restent chez vous.")
for L, old, new in [(DE, "Fehlervermeidung", "Fehleranalyse und Ursachenabstellung"),
                    (EN, "Defect prevention", "Failure analysis and root cause elimination"),
                    (FR, "Prévention des défauts", "Analyse de défaillance et élimination des causes")]:
    L["gallery"] = [new if g == old else g for g in L["gallery"]]


# ---------- Arbeitsfelder qualitätsbezogen, Hero-Grafik ----------
DE["gallery"] = [
    ("Crimp-Qualität", "Schliffbildanalyse, Crimphöhe, Auszugskraft und Werkzeugzustand."),
    ("Ultraschallschweißen", "Knotenqualität, Abzugsprüfung und Überwachung der Prozessparameter."),
    ("Löten", "Bewertung von Lötstellen, Prozessparameter und typische Fehlerbilder."),
    ("Schrumpfprozesse", "Positionierung, Dichtheit und Schrumpfparameter von Schrumpfschläuchen."),
    ("Elektrische Prüfung", "Auswertung von Prüftisch-Protokollen: Unterbrechung, Kurzschluss, Pseudofehler."),
    ("Fehleranalyse und Ursachenabstellung", "8D, Ishikawa und 5 Why bis zum Wirksamkeitsnachweis."),
    ("Prozess- und Auslandsaudits", "Lieferanten- und Prozessaudits vor Ort, im In- und Ausland."),
    ("Integriertes Managementsystem (IMS)", "Aufbau und Weiterentwicklung von QM-Systemen nach ISO 9001 im IATF-16949-Umfeld."),
    ("Qualitätsdaten und Kennzahlen", "ppm, Non-Quality-Kosten, Reklamationsquote; KPI-Dashboards und ML-Auswertung."),
]
EN["gallery"] = [
    ("Crimp quality", "Cross-section analysis, crimp height, pull-out force and tool condition."),
    ("Ultrasonic welding", "Splice quality, peel and pull testing, monitoring of process parameters."),
    ("Soldering", "Solder joint assessment, process parameters and typical defect patterns."),
    ("Heat-shrink processes", "Positioning, sealing and shrink parameters of heat-shrink tubing."),
    ("Electrical testing", "Analysis of test bench reports: opens, shorts, false failures."),
    ("Failure analysis and root cause elimination", "8D, Ishikawa and 5 Why through to proof of effectiveness."),
    ("Process audits and audits abroad", "Supplier and process audits on site, at home and abroad."),
    ("Integrated management system (IMS)", "Building and developing ISO 9001 quality systems in an IATF 16949 environment."),
    ("Quality data and KPIs", "ppm, cost of non-quality, complaint rate; KPI dashboards and ML analysis."),
]
FR["gallery"] = [
    ("Qualité du sertissage", "Analyse de coupe micrographique, hauteur de sertissage, force d'arrachement et état des outils."),
    ("Soudage par ultrasons", "Qualité des épissures, essais de pelage et d'arrachement, suivi des paramètres."),
    ("Brasage", "Évaluation des brasures, paramètres process et défauts typiques."),
    ("Thermorétraction", "Positionnement, étanchéité et paramètres des gaines thermorétractables."),
    ("Test électrique", "Analyse des rapports de banc de test : circuits ouverts, courts-circuits, faux rejets."),
    ("Analyse de défaillance et élimination des causes", "8D, Ishikawa et 5 Pourquoi jusqu'à la preuve d'efficacité."),
    ("Audits process et à l'étranger", "Audits fournisseurs et process sur site, en Tunisie et à l'étranger."),
    ("Système de management intégré (SMI)", "Mise en place et évolution de systèmes qualité ISO 9001 en environnement IATF 16949."),
    ("Données qualité et indicateurs", "ppm, coûts de non-qualité, taux de réclamation ; tableaux de bord KPI et analyse ML."),
]
DE["hero_g"] = {"de": "Deutschland", "de_s": "Ihre Zentrale", "tn": "Tunesien", "tn_s": "Ihr Lieferant", "mid": "Wir vor Ort",
                "card": "Lieferanten-Audit", "ppm": "ppm-Verlauf (Beispiel)", "c1": "Ursache gefunden", "c2": "Maßnahmen umgesetzt", "c3": "Wirksamkeit nachgewiesen"}
EN["hero_g"] = {"de": "Germany", "de_s": "Your headquarters", "tn": "Tunisia", "tn_s": "Your supplier", "mid": "Us on site",
                "card": "Supplier audit", "ppm": "ppm trend (example)", "c1": "Root cause found", "c2": "Actions implemented", "c3": "Effectiveness verified"}
FR["hero_g"] = {"de": "Allemagne", "de_s": "Votre siège", "tn": "Tunisie", "tn_s": "Votre fournisseur", "mid": "Nous sur site",
                "card": "Audit fournisseur", "ppm": "Évolution ppm (exemple)", "c1": "Cause racine identifiée", "c2": "Actions mises en place", "c3": "Efficacité vérifiée"}


# ---------- IMS-Projekt (aktive Mitwirkung bei LEONI) ----------
DE["projects"].append(("Abgeschlossen · Mitwirkung", "Integriertes Managementsystem (IMS) bei LEONI",
    "Aktive Mitarbeit an der Einführung des IMS auf Werksebene: Qualität (IATF 16949 / ISO 9001), Umwelt (ISO 14001) und Arbeitsschutz (ISO 45001) in einem gemeinsamen Prozessmodell. Mitwirkung an Prozessbeschreibungen, lokalen Standards, Schulungen und der Vorbereitung auf Zertifizierungsaudits."))
EN["projects"].append(("Completed · contributor", "Integrated management system (IMS) at LEONI",
    "Active contribution to rolling out the IMS at plant level: quality (IATF 16949 / ISO 9001), environment (ISO 14001) and occupational health and safety (ISO 45001) in one shared process model. Contributed to process descriptions, local standards, training and certification audit preparation."))
FR["projects"].append(("Terminé · contributeur", "Système de management intégré (SMI) chez LEONI",
    "Participation active au déploiement du SMI au niveau usine : qualité (IATF 16949 / ISO 9001), environnement (ISO 14001) et santé-sécurité (ISO 45001) dans un modèle de processus commun. Contribution aux descriptions de processus, standards locaux, formations et à la préparation des audits de certification."))
for L, txt in [(DE, "Mitwirkung am Integrierten Managementsystem: Qualität, Umwelt und Arbeitsschutz nach IATF 16949, ISO 14001 und ISO 45001."),
               (EN, "Contribution to the integrated management system: quality, environment and safety to IATF 16949, ISO 14001 and ISO 45001."),
               (FR, "Contribution au système de management intégré : qualité, environnement et sécurité selon IATF 16949, ISO 14001 et ISO 45001.")]:
    L["gallery"][7] = (L["gallery"][7][0], txt)
    L["timeline"][1][3].insert(1, {"de": "Aktive Mitwirkung an der Einführung des Integrierten Managementsystems (IMS) auf Werksebene",
                                   "en": "Active contribution to the plant-level rollout of the integrated management system (IMS)",
                                   "fr": "Participation active au déploiement du système de management intégré (SMI) au niveau usine"}[L["lang"]])


# ---------- Audits stärker, Schwerpunkte menschlich ----------
DE["audits"] = [
    ("Als Auditor", "Lieferanten- und Prozessaudits im In- und Ausland, darunter bei internationalen Automotive-Zulieferern in Nordafrika. Kritische Abweichungen erkannt, sauber belegt und bis zur nachgewiesenen Abstellung verfolgt."),
    ("Als Auditierter", "Als QM-Verantwortlicher zahlreiche Kunden-, Zertifizierungs- und interne Audits vorbereitet, begleitet und bestanden, auch ohne Abweichungen. Ich weiß, worauf ein Auditor achtet."),
]
EN["audits"] = [
    ("As auditor", "Supplier and process audits at home and abroad, including at international automotive suppliers in North Africa. Critical nonconformities identified, properly documented and followed up until verified closure."),
    ("As auditee", "As head of quality, prepared, hosted and passed numerous customer, certification and internal audits, including without findings. I know what an auditor looks for."),
]
FR["audits"] = [
    ("En tant qu'auditeur", "Audits fournisseurs et process en Tunisie et à l'étranger, notamment chez des équipementiers automobiles internationaux en Afrique du Nord. Écarts critiques identifiés, documentés et suivis jusqu'à leur clôture vérifiée."),
    ("En tant qu'audité", "En tant que responsable qualité, préparation et réussite de nombreux audits clients, de certification et internes, y compris sans écart. Je sais ce qu'un auditeur regarde."),
]
DE["str_h"] = "Wie ich arbeite"
DE["strengths"] = [
    ("Ich bringe alle an einen Tisch", "Werk, Kunde und Zulieferer: Ich koordiniere in vier Sprachen, führe klare Meetings und halte die Kommunikationswege kurz."),
    ("Ich entscheide auf Basis von Fakten", "Daten, Ursache, Entscheidung. Auch unter Zeitdruck bleibe ich sachlich und nachvollziehbar."),
    ("Ich grenze Serienfehler schnell ein", "Betroffene Lose isolieren, Ihren Kunden schützen, dann die Ursache abstellen."),
    ("Ich bleibe ruhig, wenn es brennt", "In Krisen stelle ich die Kommunikation zwischen Werk und Kunde wieder her und schaffe Vertrauen."),
]
EN["str_h"] = "How I work"
EN["strengths"] = [
    ("I bring everyone to the table", "Plant, customer and supplier: I coordinate in four languages, run clear meetings and keep communication lines short."),
    ("I decide based on facts", "Data, root cause, decision. Even under time pressure I stay objective and transparent."),
    ("I contain serial defects fast", "Isolate affected batches, protect your customer, then eliminate the cause."),
    ("I stay calm under pressure", "In a crisis I restore communication between plant and customer and rebuild trust."),
]
FR["str_h"] = "Ma façon de travailler"
FR["strengths"] = [
    ("Je réunis tout le monde autour de la table", "Usine, client et fournisseur : je coordonne en quatre langues, j'anime des réunions claires et je raccourcis les circuits de communication."),
    ("Je décide sur la base des faits", "Données, cause racine, décision. Même sous pression, je reste factuel et transparent."),
    ("Je confine vite les défauts série", "Isoler les lots concernés, protéger votre client, puis éliminer la cause."),
    ("Je garde mon calme en situation de crise", "En crise, je rétablis la communication entre l'usine et le client et je reconstruis la confiance."),
]
for L, txt in [(DE, "Lieferanten- und Prozessaudits im In- und Ausland, mit belegten Befunden und Verfolgung bis zur Abstellung."),
               (EN, "Supplier and process audits at home and abroad, with documented findings followed up until closure."),
               (FR, "Audits fournisseurs et process en Tunisie et à l'étranger, constats documentés et suivis jusqu'à clôture.")]:
    L["gallery"][6] = (L["gallery"][6][0], txt)


# ---------- Unterzeile neben dem Logo ----------
DE["brand_sub"] = "Qualitätspartner deutscher Unternehmen in Tunesien"
EN["brand_sub"] = "Quality partner for German companies in Tunisia"
FR["brand_sub"] = "Partenaire qualité des entreprises allemandes en Tunisie"


# ---------- Hero-Karte: 8D-Fortschritt statt ppm ----------
DE["hero_g"].update({"sub": "Werk in Tunesien · Bericht auf Deutsch", "foot": "Status: wirksam abgestellt"})
EN["hero_g"].update({"sub": "Plant in Tunisia · report in German or English", "foot": "Status: effectively resolved"})
FR["hero_g"].update({"sub": "Usine en Tunisie · rapport en allemand ou français", "foot": "Statut : résolu et vérifié"})


# ---------- Neuausrichtung: Kommunikation, akzeptierte Analysen, Anläufe/Krisen ----------
DE.update({
    "hero_sub": "Lieferanten-Audits, belastbare Ursachenanalysen und klare Kommunikation zwischen Ihrer Zentrale und dem Werk. Deutschsprachig, schnell und fachlich fundiert.",
    "hero_g": {"de": "Deutschland", "de_s": "Ihre Zentrale", "tn": "Tunesien", "tn_s": "Ihr Lieferant",
               "card": "Ursachenanalyse", "sub": "Lieferant in Tunesien · Bericht auf Deutsch",
               "lv": [("Ebene 1", "Warum ist der Fehler entstanden?"), ("Ebene 2", "Warum wurde er nicht entdeckt?"), ("Ebene 3", "Warum war das im System möglich?")],
               "foot": "Vom Kunden akzeptiert"},
    "services": [
        ("Kernleistung", "Lieferanten-Audit und Lieferantenbetreuung",
         "Ihr Auge vor Ort: Wir sehen, was im Bericht fehlt, und sorgen für klare Kommunikation zwischen Ihrer Zentrale und dem Werk.",
         ["Prozess- und Lieferantenaudits vor Ort", "Klare Kommunikationswege zwischen Zentrale, Werk und Lieferant",
          "Ursachenanalyse auf mehreren Ebenen: Entstehung, Nichtentdeckung, System", "Belastbare Beweise statt Vermutungen",
          "Prüfung vor Ort, ob Maßnahmen wirklich greifen", "Schneller, klarer Bericht auf Deutsch"]),
        ("Wenn es darauf ankommt", "Anläufe, Produktänderungen und Krisen",
         "Dort, wo unser Einsatz am stärksten spürbar ist.",
         ["Begleitung bei Neuanläufen und Produktänderungen", "Schnelle Präsenz bei Serienfehlern und Eskalationen",
          "Fehlereingrenzung, damit Ihr Kunde geschützt bleibt", "Wiederaufbau der Kommunikation zwischen Werk und Kunde"]),
        ("Auf Anfrage", "Fachliche Verstärkung",
         "Wenn Ihr Lieferant zusätzliche Unterstützung braucht.",
         ["Bereitstellung von 2 bis 3 Fachingenieuren", "Schwerpunkt Montage, Crimpen, Ultraschallschweißen",
          "Unterstützung bei 8D-Berichten, damit sie beim deutschen Kunden bestehen", "Einarbeitung des lokalen Teams"]),
    ],
    "acc_h": "Analysen, die beim deutschen Kunden bestehen",
    "acc_intro": "Viele Analysen und 8D-Berichte aus Werken werden vom deutschen Kunden abgelehnt. Unsere Analysen werden in den allermeisten Fällen akzeptiert, weil wir die deutsche Erwartung kennen.",
    "acc_no_h": "Typische Ablehnungsgründe",
    "acc_no": ["Fehlende Informationen", "Keine glaubhafte Ursache", "Keine soliden Beweise", "Schwache Korrekturmaßnahmen"],
    "acc_yes_h": "Unser Ansatz",
    "acc_yes": ["Vollständige Fakten, sauber strukturiert", "Ursache auf zwei bis drei Ebenen, denn Fehler haben selten nur einen Grund", "Belege aus dem Werk: Daten, Fotos, Messungen", "Maßnahmen, die an der Ursache ansetzen und nachweislich wirken"],
    "process": [
        ("Briefing", "Kurzes Gespräch zu Lieferant, Problem und Ziel."),
        ("Vor Ort", "Wir sehen uns Prozess und Produkt im Werk an."),
        ("Ursache", "Analyse auf mehreren Ebenen, mit Beweisen."),
        ("Abstimmung", "Klare Kommunikation zwischen Werk und Ihnen."),
        ("Bericht", "Schnell, klar und auf Deutsch."),
    ],
})
DE["benefits"][3] = ("Analysen, die überzeugen", "Ursache auf mehreren Ebenen, belegt und vom Kunden akzeptiert.")

EN.update({
    "hero_sub": "Supplier audits, solid root cause analyses and clear communication between your headquarters and the plant. German-speaking, fast and technically sound.",
    "hero_g": {"de": "Germany", "de_s": "Your headquarters", "tn": "Tunisia", "tn_s": "Your supplier",
               "card": "Root cause analysis", "sub": "Supplier in Tunisia · report in German or English",
               "lv": [("Level 1", "Why did the defect occur?"), ("Level 2", "Why was it not detected?"), ("Level 3", "Why did the system allow it?")],
               "foot": "Accepted by the customer"},
    "services": [
        ("Core service", "Supplier audit and supplier support",
         "Your eyes on the ground: we see what is missing from the report and keep communication clear between your headquarters and the plant.",
         ["Process and supplier audits on site", "Clear communication lines between headquarters, plant and supplier",
          "Multi-level root cause analysis: occurrence, non-detection, system", "Solid evidence instead of assumptions",
          "On-site check that actions really work", "Fast, clear report"]),
        ("When it matters", "Launches, product changes and crises",
         "Where our work makes the biggest difference.",
         ["Support for new launches and product changes", "Fast presence for serial defects and escalations",
          "Containment so your customer stays protected", "Restoring communication between plant and customer"]),
        ("On request", "Specialist reinforcement",
         "When your supplier needs extra support.",
         ["2 to 3 specialist engineers available", "Focus on assembly, crimping, ultrasonic welding",
          "Support with 8D reports so they hold up with German customers", "Training of the local team"]),
    ],
    "acc_h": "Analyses that hold up with German customers",
    "acc_intro": "Many analyses and 8D reports from plants are rejected by German customers. Ours are accepted in the vast majority of cases, because we know what German customers expect.",
    "acc_no_h": "Typical reasons for rejection",
    "acc_no": ["Missing information", "No credible root cause", "No solid evidence", "Weak corrective actions"],
    "acc_yes_h": "Our approach",
    "acc_yes": ["Complete facts, clearly structured", "Root cause on two to three levels, because defects rarely have one cause", "Evidence from the plant: data, photos, measurements", "Actions that address the root cause and demonstrably work"],
    "process": [
        ("Briefing", "Short call about supplier, problem and goal."),
        ("On site", "We look at process and product in the plant."),
        ("Root cause", "Multi-level analysis, backed by evidence."),
        ("Alignment", "Clear communication between plant and you."),
        ("Report", "Fast, clear and in your language."),
    ],
})
EN["benefits"][3] = ("Analyses that convince", "Root cause on several levels, backed by evidence and accepted by the customer.")

FR.update({
    "hero_sub": "Audits fournisseurs, analyses de causes solides et communication claire entre votre siège et l'usine. Germanophone, rapide et techniquement fondé.",
    "hero_g": {"de": "Allemagne", "de_s": "Votre siège", "tn": "Tunisie", "tn_s": "Votre fournisseur",
               "card": "Analyse des causes", "sub": "Fournisseur en Tunisie · rapport en allemand ou français",
               "lv": [("Niveau 1", "Pourquoi le défaut est-il apparu ?"), ("Niveau 2", "Pourquoi n'a-t-il pas été détecté ?"), ("Niveau 3", "Pourquoi le système l'a-t-il permis ?")],
               "foot": "Acceptée par le client"},
    "services": [
        ("Service principal", "Audit et suivi fournisseurs",
         "Vos yeux sur le terrain : nous voyons ce qui manque au rapport et assurons une communication claire entre votre siège et l'usine.",
         ["Audits process et fournisseurs sur site", "Circuits de communication clairs entre siège, usine et fournisseur",
          "Analyse des causes sur plusieurs niveaux : apparition, non-détection, système", "Des preuves solides plutôt que des suppositions",
          "Vérification sur site que les actions sont réellement efficaces", "Rapport rapide et clair"]),
        ("Quand ça compte", "Démarrages, modifications produit et crises",
         "Là où notre intervention fait la plus grande différence.",
         ["Accompagnement des nouveaux démarrages et modifications produit", "Présence rapide en cas de défauts série et d'escalades",
          "Confinement pour protéger votre client", "Rétablissement de la communication entre usine et client"]),
        ("Sur demande", "Renfort spécialisé",
         "Quand votre fournisseur a besoin d'un appui supplémentaire.",
         ["Mise à disposition de 2 à 3 ingénieurs spécialisés", "Spécialité assemblage, sertissage, soudage par ultrasons",
          "Appui aux rapports 8D pour qu'ils soient acceptés par les clients allemands", "Formation de l'équipe locale"]),
    ],
    "acc_h": "Des analyses acceptées par les clients allemands",
    "acc_intro": "De nombreuses analyses et rapports 8D d'usines sont rejetés par les clients allemands. Les nôtres sont acceptés dans la grande majorité des cas, car nous connaissons leurs attentes.",
    "acc_no_h": "Motifs de rejet fréquents",
    "acc_no": ["Informations manquantes", "Pas de cause racine crédible", "Pas de preuves solides", "Actions correctives faibles"],
    "acc_yes_h": "Notre approche",
    "acc_yes": ["Des faits complets, clairement structurés", "La cause sur deux à trois niveaux, car un défaut a rarement une seule cause", "Des preuves de l'usine : données, photos, mesures", "Des actions qui traitent la cause et prouvent leur efficacité"],
    "process": [
        ("Briefing", "Échange court sur le fournisseur, le problème et l'objectif."),
        ("Sur site", "Nous examinons process et produit en usine."),
        ("Cause racine", "Analyse sur plusieurs niveaux, avec preuves."),
        ("Coordination", "Communication claire entre l'usine et vous."),
        ("Rapport", "Rapide, clair et dans votre langue."),
    ],
})
FR["benefits"][3] = ("Des analyses qui convainquent", "La cause sur plusieurs niveaux, prouvée et acceptée par le client.")


# ---------- Ruf explizit auf der Startseite ----------
DE["rep_h"] = "Ein Ruf, der Türen öffnet"
DE["rep_p"] = "Über viele Jahre habe ich mit hoch angesehenen deutschen Premium-OEMs und Tier-1-Zulieferern zusammengearbeitet. Bei diesen Kunden genieße ich einen ausgezeichneten Ruf, und viele Entscheider kennen mich persönlich. Dieses Vertrauen bringe ich in jedes Mandat ein: Ihr Lieferant hat mit jemandem zu tun, dessen Analysen auf Kundenseite gehört werden."
DE["rep_note"] = "Kundennamen nennen wir aus Diskretion nicht öffentlich. Referenzen erhalten Sie gern auf Anfrage."
EN["rep_h"] = "A reputation that opens doors"
EN["rep_p"] = "For many years I have worked with highly regarded German premium OEMs and tier-1 suppliers. I have an excellent reputation with these customers, and many decision-makers know me personally. I bring this trust to every assignment: your supplier deals with someone whose analyses are heard on the customer side."
EN["rep_note"] = "For reasons of discretion we do not name clients publicly. References are available on request."
FR["rep_h"] = "Une réputation qui ouvre des portes"
FR["rep_p"] = "Depuis de nombreuses années, je travaille avec des constructeurs premium allemands et des équipementiers de rang 1 très réputés. Je bénéficie auprès d'eux d'une excellente réputation, et de nombreux décideurs me connaissent personnellement. J'apporte cette confiance à chaque mission : votre fournisseur a affaire à quelqu'un dont les analyses sont écoutées côté client."
FR["rep_note"] = "Par discrétion, nous ne citons pas nos clients publiquement. Références disponibles sur demande."


# ---------- Präzise Erfahrungsangaben, Hinweis zur Zertifizierung ----------
DE["facts"][0] = ("10+", "Jahre mit deutschen Unternehmen")
EN["facts"][0] = ("10+", "years with German companies")
FR["facts"][0] = ("10+", "ans avec des entreprises allemandes")
DE["bg_headline"] = "Gründer · B.Eng. Automatisierungstechnik (THM) · über 10 Jahre mit deutschen Unternehmen, davon über 5 Jahre im Qualitätsmanagement der Automobilindustrie"
EN["bg_headline"] = "Founder · B.Eng. Automation Engineering (THM, Germany) · 10+ years with German companies, including 5+ years in automotive quality management"
FR["bg_headline"] = "Fondateur · Bachelor of Engineering en automatisation (THM, Allemagne) · plus de 10 ans avec des entreprises allemandes, dont plus de 5 ans en management de la qualité automobile"
DE["bg_stats"][0] = ("5+ Jahre", "Qualitätsmanagement in der Automobilindustrie, seit 2023 in einer QA-Management-Funktion")
EN["bg_stats"][0] = ("5+ years", "quality management in the automotive industry, in a QA management role since 2023")
FR["bg_stats"][0] = ("5+ ans", "management de la qualité dans l'automobile, dont une fonction de QA Manager depuis 2023")
DE["cert_note"] = "Wir unterstützen Unternehmen bei Aufbau, Verbesserung und Auditvorbereitung ihrer Managementsysteme nach ISO 9001 und IATF 16949. Die Zertifizierung erfolgt ausschließlich durch eine unabhängige Zertifizierungsstelle."
EN["cert_note"] = "We support companies in setting up, improving and preparing their ISO 9001 and IATF 16949 management systems for audits. Certification is carried out exclusively by an independent certification body."
FR["cert_note"] = "Nous accompagnons les entreprises dans la mise en place, l'amélioration et la préparation aux audits de leurs systèmes de management ISO 9001 et IATF 16949. La certification est réalisée exclusivement par un organisme de certification indépendant."


# ---------- Glaubwürdigkeit: Methode statt Annahmequote, Erfahrung statt Ruf, Projektteam, Ergebnisse ----------
DE["hero_g"]["foot"] = "Belegt und nachvollziehbar"
EN["hero_g"]["foot"] = "Evidence-based and traceable"
FR["hero_g"]["foot"] = "Prouvée et traçable"

DE["acc_intro"] = "Viele Analysen und 8D-Berichte aus Werken werden vom deutschen Kunden zurückgewiesen, meist aus denselben Gründen. Wir liefern strukturierte Ursachenanalysen mit nachvollziehbaren Belegen, belastbaren Korrekturmaßnahmen und klarer Wirksamkeitsprüfung, ausgerichtet an den Anforderungen deutscher OEMs und Tier-1-Kunden."
EN["acc_intro"] = "Many analyses and 8D reports from plants are rejected by German customers, usually for the same reasons. We deliver structured root cause analyses with traceable evidence, robust corrective actions and a clear effectiveness check, aligned with the requirements of German OEMs and tier-1 customers."
FR["acc_h"] = "Des analyses conçues pour les exigences des clients allemands"
FR["acc_intro"] = "De nombreuses analyses et rapports 8D d'usines sont refusés par les clients allemands, le plus souvent pour les mêmes raisons. Nous livrons des analyses de causes structurées, avec des preuves traçables, des actions correctives solides et une vérification claire de leur efficacité, alignées sur les exigences des constructeurs allemands et des équipementiers de rang 1."

DE["benefits"][3] = ("Analysen, die überzeugen", "Ursache auf mehreren Ebenen, mit Belegen aus dem Werk und nachvollziehbar für Ihren Kunden.")
EN["benefits"][3] = ("Analyses that convince", "Root cause on several levels, with evidence from the plant and traceable for your customer.")
FR["benefits"][3] = ("Des analyses qui convainquent", "La cause sur plusieurs niveaux, avec des preuves de l'usine et traçable pour votre client.")
DE["benefits"][2] = ("Messbare Ziele", "Jede Maßnahme mit Kennzahl: ppm, Reklamationen, Non-Quality-Kosten.")
EN["benefits"][2] = ("Measurable targets", "Every action tied to a metric: ppm, complaints, cost of non-quality.")
FR["benefits"][2] = ("Des objectifs mesurables", "Chaque action reliée à un indicateur : ppm, réclamations, coûts de non-qualité.")

DE["rep_h"] = "Erfahrung auf Kundenseite"
DE["rep_p"] = "Durch meine bisherige Tätigkeit im Automotive-Qualitätsmanagement, darunter mehrere Jahre als direkte Schnittstelle zu deutschen Premium-OEMs und Tier-1-Zulieferern, kenne ich deren Erwartungen aus erster Hand. Ich weiß, welche Fragen ein Kunden-Qualitätsingenieur stellt und welche Nachweise er sehen will. Diese Erfahrung bringe ich in jedes Mandat ein."
DE["rep_note"] = "Die genannte Erfahrung stammt aus meiner früheren Anstellung. Kundennamen nennen wir aus Diskretion nicht öffentlich; berufliche Referenzen erhalten Sie gern auf Anfrage."
EN["rep_h"] = "Experience from the customer side"
EN["rep_p"] = "Through my previous work in automotive quality management, including several years as the direct interface to German premium OEMs and tier-1 suppliers, I know their expectations first-hand. I know what questions a customer quality engineer asks and what evidence they want to see. I bring this experience to every assignment."
EN["rep_note"] = "This experience comes from my previous employment. For reasons of discretion we do not name clients publicly; professional references are available on request."
FR["rep_h"] = "L'expérience du côté client"
FR["rep_p"] = "Grâce à mon parcours en management de la qualité automobile, dont plusieurs années comme interface directe avec des constructeurs premium allemands et des équipementiers de rang 1, je connais leurs attentes de l'intérieur. Je sais quelles questions pose un ingénieur qualité client et quelles preuves il attend. J'apporte cette expérience à chaque mission."
FR["rep_note"] = "Cette expérience provient de mes fonctions précédentes. Par discrétion, nous ne citons pas de clients publiquement ; des références professionnelles sont disponibles sur demande."

DE["conf_p2"] = "Deshalb nennen wir keine Kundennamen öffentlich und verwenden keine Unterlagen, Daten oder Fotos früherer Arbeitgeber oder ihrer Kunden. Berufliche Referenzen erhalten Sie gern auf Anfrage."
EN["conf_p2"] = "That is why we never name clients publicly and never use documents, data or photos belonging to former employers or their customers. Professional references are available on request."
FR["conf_p2"] = "C'est pourquoi nous ne citons aucun client publiquement et n'utilisons aucun document, donnée ou photo appartenant à d'anciens employeurs ou à leurs clients. Des références professionnelles sont disponibles sur demande."

DE["services"][2] = ("Auf Anfrage", "Fachliche Verstärkung",
    "Wenn Ihr Lieferant zusätzliche Unterstützung braucht.",
    ["Schwerpunkt Montage, Crimpen, Ultraschallschweißen",
     "Unterstützung bei 8D-Berichten nach den Anforderungen deutscher Kunden", "Einarbeitung des lokalen Teams"])
EN["services"][2] = ("On request", "Specialist reinforcement",
    "When your supplier needs extra support.",
    ["Focus on assembly, crimping, ultrasonic welding",
     "Support with 8D reports to German customer requirements", "Training of the local team"])
FR["services"][2] = ("Sur demande", "Renfort spécialisé",
    "Quand votre fournisseur a besoin d'un appui supplémentaire.",
    ["Spécialité assemblage, sertissage, soudage par ultrasons",
     "Appui aux rapports 8D selon les exigences des clients allemands", "Formation de l'équipe locale"])

DE["deliv_h"] = "Was Sie von uns erhalten"
DE["deliv"] = [("Auditbericht", "Befunde mit Belegen, Abweichungen und Risikobewertung."),
               ("Ursachenanalyse", "Entstehung, Nichtentdeckung und Systemursache, belegt mit Daten, Fotos und Messungen."),
               ("Maßnahmenplan", "Maßnahmen mit Verantwortlichen und Terminen."),
               ("Wirksamkeitsnachweis", "Prüfung vor Ort, ob die Maßnahmen greifen."),
               ("Management Summary", "Kurzfassung auf Deutsch für Ihre Entscheider.")]
EN["deliv_h"] = "What you receive"
EN["deliv"] = [("Audit report", "Findings with evidence, deviations and risk assessment."),
               ("Root cause analysis", "Occurrence, non-detection and system cause, backed by data, photos and measurements."),
               ("Action plan", "Actions with owners and deadlines."),
               ("Effectiveness check", "On-site verification that the actions work."),
               ("Management summary", "Short summary in German or English for your decision-makers.")]
FR["deliv_h"] = "Ce que vous recevez"
FR["deliv"] = [("Rapport d'audit", "Constats avec preuves, écarts et évaluation des risques."),
               ("Analyse des causes", "Apparition, non-détection et cause système, avec données, photos et mesures."),
               ("Plan d'actions", "Actions avec responsables et échéances."),
               ("Preuve d'efficacité", "Vérification sur site que les actions sont efficaces."),
               ("Synthèse de direction", "Résumé en allemand ou en français pour vos décideurs.")]

DE["projects"][0] = ("In Weiterentwicklung", "Kabelbaum-QA: ML-basierte Fehlererkennung",
    "Eigenentwicklung, bereits in einem Werk erprobt und derzeit in Weiterentwicklung. Ziel: Prüfprotokolle elektrischer Kabelbaum-Prüftische auswerten. Ein Machine-Learning-Modell soll jeden Prüfling als OK, Risiko oder NOK einstufen, wiederkehrende Fehlerbilder wie Unterbrechung, Kurzschluss oder fehlende Komponenten erkennen und echte Produktfehler von Prüftisch-Problemen wie verschlissenen Prüfnadeln unterscheiden. Die Software ist für den lokalen Betrieb im Werk ausgelegt, ohne Cloud: Produktionsdaten bleiben im Haus.")
EN["projects"][0] = ("Further development", "Wire harness QA: ML-based defect detection",
    "In-house development, already tested in a plant and currently being further developed. Goal: analyse test reports from electrical wire harness test benches. A machine learning model is designed to classify every unit as OK, risk or NOK, detect recurring fault patterns such as opens, shorts or missing components, and separate genuine product defects from test bench issues such as worn test pins. The software is designed to run locally in the plant, without the cloud: production data stays in-house.")
FR["projects"][0] = ("En amélioration", "QA faisceaux : détection de défauts par ML",
    "Développement interne, déjà testé en usine et actuellement en phase d'amélioration. Objectif : analyser les rapports des bancs de test électrique de faisceaux. Un modèle d'apprentissage automatique doit classer chaque pièce en OK, risque ou NOK, détecter les défauts récurrents comme les circuits ouverts, courts-circuits ou composants absents, et distinguer les vrais défauts produit des problèmes de banc comme des pointes de test usées. Le logiciel est conçu pour fonctionner en local dans l'usine, sans cloud : les données de production restent chez vous.")


# ---------- Kennzahlen Startseite: deutsche Industrie + Qualitätsmanagement ----------
DE["facts"] = [("10+", "Jahre deutsche Industrie"), ("5+", "Jahre Qualitätsmanagement Automotive"), ("4", "Sprachen: DE, FR, AR, EN"), ("100 %", "Einsatz in ganz Tunesien")]
EN["facts"] = [("10+", "years in German industry"), ("5+", "years of automotive quality management"), ("4", "languages: DE, FR, AR, EN"), ("100 %", "coverage across Tunisia")]
FR["facts"] = [("10+", "ans dans l'industrie allemande"), ("5+", "ans en management de la qualité automobile"), ("4", "langues : DE, FR, AR, EN"), ("100 %", "couverture de la Tunisie")]
