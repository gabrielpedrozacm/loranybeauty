"""Skincare focus: deep-skincare steps on the Hydrafacial page and a facial / skincare page."""


def apply(T, ORDER):
    h = T['hydrafacial']
    h['eyebrow'] = {'fr': 'Skincare · soin du visage', 'en': 'Skincare · facial', 'pt': 'Skincare · tratamento de rosto', 'de': 'Skincare · Gesichtsbehandlung'}
    h['lead'] = {
        'fr': "Le skincare en profondeur de l'institut : en une séance, la peau est nettoyée, exfoliée, désincrustée puis hydratée. Un teint plus frais, plus doux et plus éclatant dès la sortie.",
        'en': "The studio's deep skincare treatment: in one session, skin is cleansed, exfoliated, decongested and hydrated. A fresher, softer, glowing complexion as you walk out.",
        'pt': "O skincare em profundidade do instituto: numa só sessão, a pele é limpa, esfoliada, desobstruída e hidratada. Uma pele mais fresca, suave e luminosa logo à saída.",
        'de': "Die Tiefen-Skincare des Studios: In einer Sitzung wird die Haut gereinigt, gepeelt, von Unreinheiten befreit und mit Feuchtigkeit versorgt. Ein frischerer, weicherer und strahlender Teint direkt nach der Behandlung."}
    h['about'] = {
        'fr': ["L'Hydrafacial est bien plus qu'un soin du visage classique : c'est un nettoyage de peau en profondeur, qui va jusque dans les pores. Chez L'Or Any Beauty, il est réalisé avec la technologie Hydrafacial officielle.",
               "On ressent une aspiration douce et une sensation de fraîcheur, sans rougeurs durables : vous pouvez reprendre vos activités juste après. Anastacia choisit avec vous la formule Éclat, Deluxe ou Signature selon votre peau et vos objectifs, et vous conseille les bons gestes skincare pour prolonger le résultat."],
        'en': ["Hydrafacial is much more than a classic facial: it is a deep skin cleanse that reaches right into the pores. At L'Or Any Beauty, it is performed with the official Hydrafacial technology.",
               "You feel a gentle suction and a fresh sensation, with no lasting redness, so you can go straight back to your day. Anastacia helps you choose between the Glow, Deluxe and Signature options depending on your skin and goals, and shares the right skincare habits to make the result last."],
        'pt': ["O Hydrafacial é muito mais do que um tratamento de rosto clássico: é uma limpeza de pele em profundidade, que chega ao interior dos poros. Na L'Or Any Beauty, é feito com a tecnologia Hydrafacial oficial.",
               "Sente-se uma aspiração suave e uma sensação de frescura, sem vermelhidão duradoura: pode retomar as suas atividades logo a seguir. A Anastacia escolhe consigo a fórmula Éclat, Deluxe ou Signature conforme a sua pele e os seus objetivos, e aconselha os gestos de skincare certos para prolongar o resultado."],
        'de': ["Das Hydrafacial ist viel mehr als eine klassische Gesichtsbehandlung: Es ist eine Tiefenreinigung der Haut, die bis in die Poren wirkt. Bei L'Or Any Beauty wird es mit der offiziellen Hydrafacial-Technologie durchgeführt.",
               "Man spürt ein sanftes Ansaugen und ein frisches Gefühl, ohne anhaltende Rötungen: Sie können direkt danach Ihren Alltag fortsetzen. Anastacia wählt mit Ihnen die Variante Éclat, Deluxe oder Signature, passend zu Ihrer Haut und Ihren Zielen, und gibt Ihnen Skincare-Tipps, damit das Resultat länger hält."]}
    h['steps_h'] = {'fr': 'Un skincare en profondeur, en 3 étapes', 'en': 'Deep skincare in 3 steps', 'pt': 'Um skincare em profundidade, em 3 etapas', 'de': 'Tiefen-Skincare in 3 Schritten'}
    h['steps_eyebrow'] = {'fr': 'Le déroulé du soin', 'en': 'How it works', 'pt': 'Como funciona', 'de': 'So funktioniert es'}
    h['steps'] = {
        'fr': [("Nettoyer et exfolier", "La peau est nettoyée puis exfoliée en douceur pour éliminer les cellules mortes et révéler un grain de peau plus lisse."),
               ("Extraire et hydrater", "Une aspiration douce désincruste les pores (points noirs, impuretés), pendant que la peau est hydratée."),
               ("Infuser et protéger", "Des sérums hydratants et antioxydants sont infusés dans la peau, pour un teint repulpé, lumineux et protégé.")],
        'en': [("Cleanse and exfoliate", "Skin is cleansed, then gently exfoliated to remove dead cells and reveal a smoother texture."),
               ("Extract and hydrate", "Gentle suction clears out pores (blackheads, impurities) while the skin is hydrated."),
               ("Infuse and protect", "Hydrating, antioxidant serums are infused into the skin for a plumped, glowing, protected complexion.")],
        'pt': [("Limpar e esfoliar", "A pele é limpa e depois esfoliada suavemente para eliminar as células mortas e revelar uma textura mais lisa."),
               ("Extrair e hidratar", "Uma aspiração suave desobstrui os poros (pontos negros, impurezas), enquanto a pele é hidratada."),
               ("Infundir e proteger", "Séruns hidratantes e antioxidantes são aplicados na pele, para uma pele preenchida, luminosa e protegida.")],
        'de': [("Reinigen und peelen", "Die Haut wird gereinigt und sanft gepeelt, um abgestorbene Hautzellen zu entfernen und ein glatteres Hautbild zu zeigen."),
               ("Extrahieren und hydratisieren", "Sanftes Ansaugen befreit die Poren (Mitesser, Unreinheiten), während die Haut mit Feuchtigkeit versorgt wird."),
               ("Einschleusen und schützen", "Feuchtigkeitsspendende, antioxidative Seren werden in die Haut eingeschleust, für einen aufgepolsterten, strahlenden und geschützten Teint.")]}
    h['benefits'] = {
        'fr': ["Nettoyage de peau en profondeur, pores désobstrués", "Hydratation intense, traits adoucis", "Éclat visible dès la première séance", "Pas d'éviction sociale : maquillage idéalement le lendemain"],
        'en': ["Deep skin cleanse, unclogged pores", "Intense hydration, softer fine lines", "Visible glow from the first session", "No downtime: ideally wait until the next day for make-up"],
        'pt': ["Limpeza de pele em profundidade, poros desobstruídos", "Hidratação intensa, traços suavizados", "Luminosidade visível logo na primeira sessão", "Sem tempo de recuperação: maquilhagem de preferência no dia seguinte"],
        'de': ["Tiefenreinigung der Haut, befreite Poren", "Intensive Feuchtigkeit, gemilderte Fältchen", "Sichtbares Strahlen ab der ersten Sitzung", "Keine Ausfallzeit: Make-up idealerweise erst am nächsten Tag"]}

    h['gallery_eyebrow'] = {'fr': 'La technologie', 'en': 'The technology', 'pt': 'A tecnologia', 'de': 'Die Technologie'}
    h['gallery_h'] = {'fr': 'Hydrafacial officiel à Genève', 'en': 'Official Hydrafacial in Geneva', 'pt': 'Hydrafacial oficial em Genebra', 'de': 'Offizielles Hydrafacial in Genf'}
    h['gallery'] = [
        ('hf-tip.jpg', {'fr': "L'embout Hydrafacial nettoie et hydrate la peau en même temps.", 'en': 'The Hydrafacial tip cleanses and hydrates the skin at the same time.', 'pt': 'A ponteira Hydrafacial limpa e hidrata a pele ao mesmo tempo.', 'de': 'Der Hydrafacial-Aufsatz reinigt die Haut und spendet gleichzeitig Feuchtigkeit.'},
         {'fr': 'Soin Hydrafacial à Genève, embout sur la joue', 'en': 'Hydrafacial treatment in Geneva, tip on the cheek', 'pt': 'Tratamento Hydrafacial em Genebra, ponteira na face', 'de': 'Hydrafacial-Behandlung in Genf, Aufsatz auf der Wange'}),
        ('hf-machine.jpg', {'fr': 'La technologie Hydrafacial officielle.', 'en': 'Official Hydrafacial technology.', 'pt': 'A tecnologia Hydrafacial oficial.', 'de': 'Die offizielle Hydrafacial-Technologie.'},
         {'fr': 'Machine Hydrafacial officielle', 'en': 'Official Hydrafacial machine', 'pt': 'Máquina Hydrafacial oficial', 'de': 'Offizielles Hydrafacial-Gerät'}),
        ('hf-serums.jpg', {'fr': 'Des solutions professionnelles Hydrafacial, infusées dans la peau.', 'en': 'Professional Hydrafacial solutions, infused into the skin.', 'pt': 'Soluções profissionais Hydrafacial, aplicadas na pele.', 'de': 'Professionelle Hydrafacial-Lösungen, in die Haut eingeschleust.'},
         {'fr': 'Sérums professionnels Hydrafacial', 'en': 'Professional Hydrafacial serums', 'pt': 'Séruns profissionais Hydrafacial', 'de': 'Professionelle Hydrafacial-Seren'}),
    ]
    h['og'] = 'hf-tip.jpg'

    T['skincare'] = {
        'slug': {'fr': 'soin-visage-skincare-geneve', 'en': 'facial-skincare-geneva', 'pt': 'tratamento-rosto-skincare-genebra', 'de': 'gesichtsbehandlung-skincare-genf'},
        'name': {'fr': 'Soin du visage & skincare', 'en': 'Facials & skincare', 'pt': 'Tratamentos de rosto & skincare', 'de': 'Gesichtsbehandlung & Skincare'},
        'eyebrow': {'fr': 'Skincare', 'en': 'Skincare', 'pt': 'Skincare', 'de': 'Skincare'},
        'h1': {'fr': 'Soin du visage & skincare à Genève', 'en': 'Facials & skincare in Geneva', 'pt': 'Tratamentos de rosto & skincare em Genebra', 'de': 'Gesichtsbehandlung & Skincare in Genf'},
        'lead': {'fr': "Nettoyage de peau en profondeur, hydratation, éclat : des soins du visage adaptés à votre peau, de l'Hydrafacial au soin personnalisé et au soin Expert LED.",
                 'en': "Deep skin cleansing, hydration, glow: facials tailored to your skin, from Hydrafacial to the personalised facial and the Expert LED facial.",
                 'pt': "Limpeza de pele em profundidade, hidratação, luminosidade: tratamentos de rosto adaptados à sua pele, do Hydrafacial ao tratamento personalizado e ao tratamento Expert LED.",
                 'de': "Tiefenreinigung, Feuchtigkeit, Strahlkraft: Gesichtsbehandlungen, abgestimmt auf Ihre Haut, vom Hydrafacial über die individuelle Gesichtsbehandlung bis zur Expert-LED-Behandlung."},
        'about_h': {'fr': 'Un skincare sur mesure', 'en': 'Skincare tailored to you', 'pt': 'Um skincare à medida', 'de': 'Skincare nach Mass'},
        'about': {
            'fr': ["Chaque soin commence par l'écoute de votre peau : sèche, mixte, grasse ou sensible, elle n'a pas les mêmes besoins. Anastacia choisit avec vous le soin le plus adapté et vous conseille les bons gestes skincare à poursuivre à la maison.",
                   "Pour un nettoyage de peau en profondeur et un éclat immédiat, l'Hydrafacial est le soin phare de l'institut. Le soin visage personnalisé respecte les peaux sensibles, et le soin Expert LED associe le soin du visage à la lumière LED."],
            'en': ["Every treatment starts by listening to your skin: dry, combination, oily or sensitive, each has different needs. Anastacia helps you choose the right treatment and shares the skincare habits to keep up at home.",
                   "For a deep skin cleanse and an instant glow, Hydrafacial is the studio's signature treatment. The personalised facial respects sensitive skin, and the Expert LED facial combines a facial with LED light."],
            'pt': ["Cada tratamento começa por ouvir a sua pele: seca, mista, oleosa ou sensível, cada uma tem necessidades diferentes. A Anastacia escolhe consigo o tratamento mais adequado e aconselha os gestos de skincare a continuar em casa.",
                   "Para uma limpeza de pele em profundidade e luminosidade imediata, o Hydrafacial é o tratamento de assinatura do instituto. O tratamento personalizado respeita as peles sensíveis, e o tratamento Expert LED junta o tratamento de rosto à luz LED."],
            'de': ["Jede Behandlung beginnt damit, auf Ihre Haut zu hören: Trockene, Misch-, fettige oder empfindliche Haut hat unterschiedliche Bedürfnisse. Anastacia wählt mit Ihnen die passende Behandlung und gibt Ihnen Skincare-Tipps für zu Hause.",
                   "Für eine Tiefenreinigung und sofortiges Strahlen ist das Hydrafacial die Signature-Behandlung des Studios. Die individuelle Gesichtsbehandlung respektiert empfindliche Haut, und die Expert-LED-Behandlung verbindet die Gesichtsbehandlung mit LED-Licht."]},
        'benefits': {
            'fr': ["Nettoyage de peau en profondeur", "Peau hydratée, douce et lumineuse", "Un soin adapté à votre type de peau", "Des conseils skincare pour la maison"],
            'en': ["Deep skin cleansing", "Hydrated, soft, glowing skin", "A treatment matched to your skin type", "Skincare tips for home"],
            'pt': ["Limpeza de pele em profundidade", "Pele hidratada, suave e luminosa", "Um tratamento adaptado ao seu tipo de pele", "Conselhos de skincare para casa"],
            'de': ["Tiefenreinigung der Haut", "Hydratisierte, weiche, strahlende Haut", "Eine Behandlung passend zu Ihrem Hauttyp", "Skincare-Tipps für zu Hause"]},
        'choose_h': {'fr': 'Quel soin pour votre peau ?', 'en': 'Which facial for your skin?', 'pt': 'Que tratamento para a sua pele?', 'de': 'Welche Behandlung für Ihre Haut?'},
        'choose': {
            'fr': [("Hydrafacial", "dès 190 CHF", "Nettoyage de peau en profondeur, pores désobstrués et éclat immédiat. Le soin phare de l'institut.", 'hydrafacial'),
                   ("Soin visage personnalisé", "120 CHF", "Un soin pensé pour votre peau, avec des gestes et des produits choisis pour respecter sa sensibilité.", None),
                   ("Soin visage Expert LED", "150 CHF", "Le soin du visage associé à la lumière LED.", None)],
            'en': [("Hydrafacial", "from CHF 190", "Deep skin cleanse, unclogged pores and an instant glow. The studio's signature treatment.", 'hydrafacial'),
                   ("Personalised facial", "CHF 120", "A facial built around your skin, with techniques and products chosen to respect its sensitivity.", None),
                   ("Expert LED facial", "CHF 150", "A facial combined with LED light.", None)],
            'pt': [("Hydrafacial", "desde 190 CHF", "Limpeza de pele em profundidade, poros desobstruídos e luminosidade imediata. O tratamento de assinatura do instituto.", 'hydrafacial'),
                   ("Tratamento de rosto personalizado", "120 CHF", "Um tratamento pensado para a sua pele, com gestos e produtos escolhidos para respeitar a sua sensibilidade.", None),
                   ("Tratamento de rosto Expert LED", "150 CHF", "O tratamento de rosto combinado com a luz LED.", None)],
            'de': [("Hydrafacial", "ab CHF 190", "Tiefenreinigung, befreite Poren und sofortiges Strahlen. Die Signature-Behandlung des Studios.", 'hydrafacial'),
                   ("Individuelle Gesichtsbehandlung", "CHF 120", "Eine Behandlung, die auf Ihre Haut abgestimmt ist, mit Techniken und Produkten, die ihre Empfindlichkeit respektieren.", None),
                   ("Gesichtsbehandlung Expert LED", "CHF 150", "Die Gesichtsbehandlung kombiniert mit LED-Licht.", None)]},
        'groups': [('p-visage', 1), ('p-visage', 0)], 'faq': [4, 2, 3, 9, 0], 'care': 'c-p-hydra', 'review_tag': 'Hydrafacial',
        'ba': [('ba1a', 'ba1b'), ('ba2a', 'ba2b')],
        'ba_alt': {'fr': 'Soin du visage Genève', 'en': 'Facial Geneva', 'pt': 'Tratamento de rosto Genebra', 'de': 'Gesichtsbehandlung Genf'},
        'service_type': 'Soin du visage',
    }
    ORDER.insert(0, 'skincare')
