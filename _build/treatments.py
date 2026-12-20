"""Treatment landing pages, one per treatment and language.
Prices, FAQ answers, aftercare tips and reviews are copied from the home page, so they stay in step with it."""
import json, os, re
from bs4 import BeautifulSoup
from langsplit import LANGS, SITE, strip_other_langs, absolutize, hreflang_links

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SRC = os.path.join(ROOT, '_build', 'index.multi.html')
HOME = {'fr': '/', 'en': '/en/', 'pt': '/pt/', 'de': '/de/'}
BOOK = 'https://salonkee.ch/salon/lor-any-beauty'

UI = {
 'home': {'fr': 'Accueil', 'en': 'Home', 'pt': 'Início', 'de': 'Startseite'},
 'treat': {'fr': 'Soins', 'en': 'Treatments', 'pt': 'Tratamentos', 'de': 'Behandlungen'},
 'book': {'fr': 'Prendre rendez-vous', 'en': 'Book an appointment', 'pt': 'Marcar uma sessão', 'de': 'Termin buchen'},
 'see_prices': {'fr': 'Voir les tarifs', 'en': 'See prices', 'pt': 'Ver preços', 'de': 'Preise ansehen'},
 'reviews_n': {'fr': '18 avis vérifiés', 'en': '18 verified reviews', 'pt': '18 avaliações verificadas', 'de': '18 verifizierte Bewertungen'},
 'near': {'fr': 'À deux pas de la gare Cornavin', 'en': 'Steps from Cornavin station', 'pt': 'A dois passos da estação Cornavin', 'de': 'Wenige Schritte vom Bahnhof Cornavin'},
 'city': {'fr': 'Genève', 'en': 'Geneva', 'pt': 'Genebra', 'de': 'Genf'},
 'why': {'fr': 'Les bienfaits', 'en': 'The benefits', 'pt': 'Os benefícios', 'de': 'Die Vorteile'},
 'results': {'fr': 'Avant / Après', 'en': 'Before / After', 'pt': 'Antes / Depois', 'de': 'Vorher / Nachher'},
 'results_h': {'fr': 'Des résultats visibles', 'en': 'Visible results', 'pt': 'Resultados visíveis', 'de': 'Sichtbare Resultate'},
 'before': {'fr': 'Avant', 'en': 'Before', 'pt': 'Antes', 'de': 'Vorher'},
 'after': {'fr': 'Après', 'en': 'After', 'pt': 'Depois', 'de': 'Nachher'},
 'vary': {'fr': 'Photos de clientes de l\'institut. Les résultats varient selon chaque peau.', 'en': 'Photos of clients of the studio. Results vary from one skin to another.', 'pt': 'Fotos de clientes do instituto. Os resultados variam de pele para pele.', 'de': 'Fotos von Kundinnen des Studios. Die Resultate sind von Haut zu Haut verschieden.'},
 'prices': {'fr': 'Tarifs', 'en': 'Prices', 'pt': 'Preços', 'de': 'Preise'},
 'prices_note': {'fr': 'Tarifs en francs suisses. Réservation en ligne via Salonkee · Paiement en espèces privilégié.', 'en': 'Prices in Swiss francs. Online booking via Salonkee · Cash payment preferred.', 'pt': 'Preços em francos suíços. Marcação online pela Salonkee · Pagamento preferencialmente em numerário.', 'de': 'Preise in Schweizer Franken. Online-Buchung über Salonkee · Barzahlung bevorzugt.'},
 'care': {'fr': 'Avant & après votre soin', 'en': 'Before & after your treatment', 'pt': 'Antes & depois do tratamento', 'de': 'Vor & nach Ihrer Behandlung'},
 'care_h': {'fr': 'Les bons gestes', 'en': 'Simple steps for lasting results', 'pt': 'Os gestos certos', 'de': 'Einfache Tipps'},
 'faq': {'fr': 'Questions fréquentes', 'en': 'Frequently asked questions', 'pt': 'Perguntas frequentes', 'de': 'Häufige Fragen'},
 'rev': {'fr': 'Avis clientes', 'en': 'Client reviews', 'pt': 'Avaliações de clientes', 'de': 'Kundenbewertungen'},
 'rev_h': {'fr': 'Elles en parlent mieux que nous', 'en': 'In their own words', 'pt': 'Elas dizem-no melhor do que nós', 'de': 'Das sagen unsere Kundinnen'},
 'visit': {'fr': 'Venir à l\'institut', 'en': 'Visit the studio', 'pt': 'Visitar o instituto', 'de': 'Ins Studio kommen'},
 'hours': {'fr': 'Mardi – Vendredi 10:00 – 19:00 · Samedi 09:00 – 17:00 · Dimanche et lundi fermé',
           'en': 'Tuesday – Friday 10:00 – 19:00 · Saturday 09:00 – 17:00 · Closed Sunday and Monday',
           'pt': 'Terça – Sexta 10:00 – 19:00 · Sábado 09:00 – 17:00 · Domingo e segunda fechado',
           'de': 'Dienstag – Freitag 10:00 – 19:00 · Samstag 09:00 – 17:00 · Sonntag und Montag geschlossen'},
 'other': {'fr': 'Découvrir aussi', 'en': 'Also discover', 'pt': 'Descubra também', 'de': 'Entdecken Sie auch'},
 'all': {'fr': 'Toute la carte des soins', 'en': 'Full treatment menu', 'pt': 'Carta completa de tratamentos', 'de': 'Alle Behandlungen'},
 'women': {'fr': 'Femmes', 'en': 'Women', 'pt': 'Mulheres', 'de': 'Frauen'},
 'men': {'fr': 'Hommes', 'en': 'Men', 'pt': 'Homens', 'de': 'Männer'},
 'footer': {'fr': 'Là où votre peau raconte une nouvelle histoire', 'en': 'Where your skin tells a new story', 'pt': 'Onde a sua pele conta uma nova história', 'de': 'Wo Ihre Haut eine neue Geschichte erzählt'},
 'our': {'fr': 'Nos soins', 'en': 'Our treatments', 'pt': 'Os nossos tratamentos', 'de': 'Unsere Behandlungen'},
}

# FAQ items on the home page, in order: 0 booking, 1 payment, 2 Hydrafacial pain, 3 Hydrafacial frequency,
# 4 make-up, 5 wood therapy sessions, 6 wax hair length, 7 men, 8 gift cards, 9 contraindications, 10 parking
T = {
 'hydrafacial': {
  'slug': {'fr': 'hydrafacial-geneve', 'en': 'hydrafacial-geneva', 'pt': 'hydrafacial-genebra', 'de': 'hydrafacial-genf'},
  'name': {'fr': 'Hydrafacial', 'en': 'Hydrafacial', 'pt': 'Hydrafacial', 'de': 'Hydrafacial'},
  'eyebrow': {'fr': 'Soin du visage', 'en': 'Facial', 'pt': 'Tratamento de rosto', 'de': 'Gesichtsbehandlung'},
  'h1': {'fr': 'Hydrafacial à Genève', 'en': 'Hydrafacial in Geneva', 'pt': 'Hydrafacial em Genebra', 'de': 'Hydrafacial in Genf'},
  'lead': {'fr': "Le soin signature de l'institut : en une séance, la peau est nettoyée en profondeur, exfoliée puis hydratée. Un teint plus frais, plus doux et plus éclatant dès la sortie.",
           'en': "The studio's signature treatment: in one session, skin is deep-cleansed, exfoliated and hydrated. A fresher, softer, glowing complexion as you walk out.",
           'pt': "O tratamento de assinatura do instituto: numa só sessão, a pele é limpa em profundidade, esfoliada e hidratada. Uma pele mais fresca, suave e luminosa logo à saída.",
           'de': "Die Signature-Behandlung des Studios: In einer Sitzung wird die Haut tiefengereinigt, gepeelt und mit Feuchtigkeit versorgt. Ein frischerer, weicherer und strahlender Teint direkt nach der Behandlung."},
  'about_h': {'fr': 'Le soin Hydrafacial', 'en': 'The Hydrafacial treatment', 'pt': 'O tratamento Hydrafacial', 'de': 'Die Hydrafacial-Behandlung'},
  'about': {
   'fr': ["Chez L'Or Any Beauty, l'Hydrafacial est réalisé avec la technologie Hydrafacial officielle. Le soin se déroule en plusieurs étapes : nettoyage et exfoliation, extraction douce des impuretés, puis infusion de sérums hydratants adaptés à votre peau.",
          "On ressent une aspiration douce et une sensation de fraîcheur, sans rougeurs durables : vous pouvez reprendre vos activités juste après. Anastacia choisit avec vous la formule Éclat, Deluxe ou Signature selon votre peau et vos objectifs."],
   'en': ["At L'Or Any Beauty, the Hydrafacial is performed with the official Hydrafacial technology. The treatment works in steps: cleansing and exfoliation, gentle extraction of impurities, then an infusion of hydrating serums suited to your skin.",
          "You feel a gentle suction and a fresh sensation, with no lasting redness, so you can go straight back to your day. Anastacia helps you choose between the Glow, Deluxe and Signature options depending on your skin and goals."],
   'pt': ["Na L'Or Any Beauty, o Hydrafacial é feito com a tecnologia Hydrafacial oficial. O tratamento decorre por etapas: limpeza e esfoliação, extração suave das impurezas e, por fim, aplicação de séruns hidratantes adaptados à sua pele.",
          "Sente-se uma aspiração suave e uma sensação de frescura, sem vermelhidão duradoura: pode retomar as suas atividades logo a seguir. A Anastacia escolhe consigo a fórmula Éclat, Deluxe ou Signature conforme a sua pele e os seus objetivos."],
   'de': ["Bei L'Or Any Beauty wird das Hydrafacial mit der offiziellen Hydrafacial-Technologie durchgeführt. Die Behandlung erfolgt in Schritten: Reinigung und Peeling, sanfte Extraktion von Unreinheiten und anschliessend das Einschleusen feuchtigkeitsspendender Seren, abgestimmt auf Ihre Haut.",
          "Man spürt ein sanftes Ansaugen und ein frisches Gefühl, ohne anhaltende Rötungen: Sie können direkt danach Ihren Alltag fortsetzen. Anastacia wählt mit Ihnen die Variante Éclat, Deluxe oder Signature, passend zu Ihrer Haut und Ihren Zielen."]},
  'benefits': {
   'fr': ["Pores désobstrués, peau plus nette", "Hydratation intense, traits adoucis", "Éclat visible dès la première séance", "Pas d'éviction sociale : maquillage idéalement le lendemain"],
   'en': ["Unclogged pores, clearer skin", "Intense hydration, softer fine lines", "Visible glow from the first session", "No downtime: ideally wait until the next day for make-up"],
   'pt': ["Poros desobstruídos, pele mais limpa", "Hidratação intensa, traços suavizados", "Luminosidade visível logo na primeira sessão", "Sem tempo de recuperação: maquilhagem de preferência no dia seguinte"],
   'de': ["Befreite Poren, klarere Haut", "Intensive Feuchtigkeit, gemilderte Fältchen", "Sichtbares Strahlen ab der ersten Sitzung", "Keine Ausfallzeit: Make-up idealerweise erst am nächsten Tag"]},
  'groups': [('p-visage', 0)], 'faq': [2, 3, 4, 9, 0], 'care': 'c-p-hydra', 'review_tag': 'Hydrafacial',
  'ba': [('ba%da' % i, 'ba%db' % i) for i in range(1, 7)],
  'ba_alt': {'fr': 'Hydrafacial Genève', 'en': 'Hydrafacial Geneva', 'pt': 'Hydrafacial Genebra', 'de': 'Hydrafacial Genf'},
  'service_type': 'Hydrafacial',
 },
 'maderotherapie': {
  'slug': {'fr': 'maderotherapie-geneve', 'en': 'wood-therapy-geneva', 'pt': 'maderoterapia-genebra', 'de': 'holztherapie-genf'},
  'name': {'fr': 'Madérothérapie', 'en': 'Wood therapy', 'pt': 'Maderoterapia', 'de': 'Holztherapie'},
  'eyebrow': {'fr': 'Soin du corps', 'en': 'Body treatment', 'pt': 'Tratamento de corpo', 'de': 'Körperbehandlung'},
  'h1': {'fr': 'Madérothérapie à Genève', 'en': 'Wood therapy in Geneva', 'pt': 'Maderoterapia em Genebra', 'de': 'Holztherapie in Genf'},
  'lead': {'fr': "Un massage aux instruments en bois qui draine, raffermit et tonifie, pour lisser l'aspect de la peau et travailler la cellulite.",
           'en': "A massage with wooden tools that drains, firms and tones, to smooth the look of the skin and target cellulite.",
           'pt': "Uma massagem com instrumentos de madeira que drena, refirma e tonifica, para alisar o aspeto da pele e tratar a celulite.",
           'de': "Eine Massage mit Holzinstrumenten, die entwässert, strafft und tonisiert, um das Hautbild zu glätten und Cellulite zu behandeln."},
  'about_h': {'fr': 'La madérothérapie', 'en': 'Wood therapy (madérothérapie)', 'pt': 'A maderoterapia', 'de': 'Die Holztherapie (Madérothérapie)'},
  'about': {
   'fr': ["La madérothérapie est un massage réalisé avec des instruments en bois de différentes formes. Les gestes, appuyés et rythmés, stimulent la circulation, aident à drainer et travaillent les zones où la cellulite et le relâchement se voient le plus.",
          "Les meilleurs résultats s'obtiennent en cure de plusieurs séances rapprochées. Lors de la première séance, Anastacia définit avec vous les zones à travailler et le rythme adapté à vos objectifs. La madérothérapie peut être associée au drainage lymphatique."],
   'en': ["Wood therapy is a massage performed with wooden tools of different shapes. Firm, rhythmic movements stimulate circulation, help drainage and work on the areas where cellulite and loss of firmness show most.",
          "Best results come from a course of several sessions close together. At your first session, Anastacia agrees with you the areas to work on and the right rhythm for your goals. Wood therapy can be combined with lymphatic drainage."],
   'pt': ["A maderoterapia é uma massagem feita com instrumentos de madeira de várias formas. Os movimentos, firmes e ritmados, estimulam a circulação, ajudam a drenar e trabalham as zonas onde a celulite e a flacidez mais se notam.",
          "Os melhores resultados obtêm-se num ciclo de várias sessões próximas. Na primeira sessão, a Anastacia define consigo as zonas a tratar e o ritmo adequado aos seus objetivos. A maderoterapia pode ser combinada com drenagem linfática."],
   'de': ["Die Holztherapie ist eine Massage mit Holzinstrumenten in verschiedenen Formen. Kräftige, rhythmische Bewegungen regen die Zirkulation an, unterstützen die Entwässerung und bearbeiten die Zonen, an denen Cellulite und Erschlaffung am meisten sichtbar sind.",
          "Die besten Resultate erzielen Sie mit einer Kur aus mehreren Sitzungen in kurzen Abständen. In der ersten Sitzung legt Anastacia mit Ihnen die Zonen und den passenden Rhythmus für Ihre Ziele fest. Die Holztherapie lässt sich mit Lymphdrainage kombinieren."]},
  'benefits': {
   'fr': ["Aspect de la peau plus lisse", "Silhouette raffermie et tonifiée", "Sensation de jambes plus légères", "Résultats progressifs au fil de la cure"],
   'en': ["Smoother-looking skin", "Firmer, more toned silhouette", "Lighter-feeling legs", "Results that build over the course"],
   'pt': ["Pele com aspeto mais liso", "Silhueta mais firme e tonificada", "Sensação de pernas mais leves", "Resultados progressivos ao longo do ciclo"],
   'de': ["Glatteres Hautbild", "Straffere, tonisierte Silhouette", "Gefühl leichterer Beine", "Resultate, die sich im Lauf der Kur aufbauen"]},
  'groups': [('p-corps', 0)], 'faq': [5, 9, 0], 'care': 'c-p-corps', 'review_tag': None,
  'ba': [('ba7a', 'ba7b')],
  'ba_alt': {'fr': 'Madérothérapie Genève, cellulite', 'en': 'Wood therapy Geneva, cellulite', 'pt': 'Maderoterapia Genebra, celulite', 'de': 'Holztherapie Genf, Cellulite'},
  'service_type': 'Madérothérapie',
 },
 'drainage': {
  'slug': {'fr': 'drainage-lymphatique-geneve', 'en': 'lymphatic-drainage-geneva', 'pt': 'drenagem-linfatica-genebra', 'de': 'lymphdrainage-genf'},
  'name': {'fr': 'Drainage lymphatique', 'en': 'Lymphatic drainage', 'pt': 'Drenagem linfática', 'de': 'Lymphdrainage'},
  'eyebrow': {'fr': 'Soin du corps', 'en': 'Body treatment', 'pt': 'Tratamento de corpo', 'de': 'Körperbehandlung'},
  'h1': {'fr': 'Drainage lymphatique à Genève', 'en': 'Lymphatic drainage in Geneva', 'pt': 'Drenagem linfática em Genebra', 'de': 'Lymphdrainage in Genf'},
  'lead': {'fr': "Des gestes doux et rythmés qui stimulent la circulation, soulagent les jambes lourdes et apportent une sensation de légèreté.",
           'en': "Gentle, rhythmic movements that boost circulation, relieve heavy legs and leave you feeling lighter.",
           'pt': "Movimentos suaves e ritmados que estimulam a circulação, aliviam as pernas pesadas e trazem uma sensação de leveza.",
           'de': "Sanfte, rhythmische Bewegungen, die die Zirkulation anregen, schwere Beine entlasten und für ein Gefühl von Leichtigkeit sorgen."},
  'about_h': {'fr': 'Le drainage lymphatique', 'en': 'Lymphatic drainage', 'pt': 'A drenagem linfática', 'de': 'Die Lymphdrainage'},
  'about': {
   'fr': ["Le drainage lymphatique manuel est un massage doux, lent et rythmé, qui accompagne la circulation de la lymphe. Il est apprécié en cas de jambes lourdes, de rétention d'eau ou de ventre gonflé.",
          "Deux formats sont proposés : un drainage ciblé, concentré sur la zone du ventre, ou un drainage complet du corps. Associé à la madérothérapie, il permet d'aller plus loin dans le travail de la silhouette."],
   'en': ["Manual lymphatic drainage is a gentle, slow and rhythmic massage that supports the flow of lymph. It is popular for heavy legs, water retention or bloating.",
          "Two formats are available: a targeted drainage focused on the stomach area, or a full-body drainage. Combined with wood therapy, it takes your body contouring further."],
   'pt': ["A drenagem linfática manual é uma massagem suave, lenta e ritmada, que acompanha a circulação da linfa. É procurada em caso de pernas pesadas, retenção de líquidos ou barriga inchada.",
          "Há dois formatos: uma drenagem localizada, concentrada na zona da barriga, ou uma drenagem do corpo inteiro. Combinada com a maderoterapia, permite ir mais longe no trabalho da silhueta."],
   'de': ["Die manuelle Lymphdrainage ist eine sanfte, langsame und rhythmische Massage, die den Fluss der Lymphe unterstützt. Sie wird bei schweren Beinen, Wassereinlagerungen oder Blähbauch geschätzt.",
          "Zwei Varianten stehen zur Wahl: eine gezielte Drainage im Bauchbereich oder eine Ganzkörper-Lymphdrainage. In Kombination mit der Holztherapie gehen Sie bei der Silhouette noch weiter."]},
  'benefits': {
   'fr': ["Jambes plus légères", "Sensation de dégonflement", "Un moment de détente profonde", "Complément idéal de la madérothérapie"],
   'en': ["Lighter legs", "Less puffiness", "Deep relaxation", "The ideal partner to wood therapy"],
   'pt': ["Pernas mais leves", "Sensação de desinchar", "Um momento de relaxamento profundo", "O complemento ideal da maderoterapia"],
   'de': ["Leichtere Beine", "Weniger Schwellungen", "Tiefe Entspannung", "Die ideale Ergänzung zur Holztherapie"]},
  'groups': [('p-corps', 1)], 'faq': [9, 0, 10], 'care': 'c-p-corps', 'review_tag': None,
  'ba': [], 'ba_alt': {}, 'service_type': 'Drainage lymphatique',
 },
 'epilation': {
  'slug': {'fr': 'epilation-cire-geneve', 'en': 'waxing-geneva', 'pt': 'depilacao-cera-genebra', 'de': 'waxing-genf'},
  'name': {'fr': 'Épilation à la cire', 'en': 'Waxing', 'pt': 'Depilação com cera', 'de': 'Waxing'},
  'eyebrow': {'fr': 'Épilation', 'en': 'Waxing', 'pt': 'Depilação', 'de': 'Waxing'},
  'h1': {'fr': 'Épilation à la cire à Genève', 'en': 'Waxing in Geneva', 'pt': 'Depilação com cera em Genebra', 'de': 'Waxing in Genf'},
  'lead': {'fr': "Épilation à la cire chaude pour femmes et hommes, suivie d'un gommage aux gants exfoliants pour une peau douce.",
           'en': "Hot wax hair removal for women and men, followed by an exfoliating glove scrub for soft skin.",
           'pt': "Depilação com cera quente para mulheres e homens, seguida de esfoliação com luvas para uma pele suave.",
           'de': "Haarentfernung mit Warmwachs für Frauen und Männer, mit anschliessendem Peeling mit Handschuhen für weiche Haut."},
  'about_h': {'fr': "L'épilation à la cire chaude", 'en': 'Hot wax hair removal', 'pt': 'A depilação com cera quente', 'de': 'Haarentfernung mit Warmwachs'},
  'about': {
   'fr': ["À l'institut, l'épilation se fait à la cire chaude, suivie d'un gommage aux gants exfoliants pour laisser la peau douce. Toutes les zones sont proposées, à l'unité ou en forfait à prix réduit.",
          "Les hommes sont aussi les bienvenus, avec une carte dédiée : dos, torse, épaules, bras, jambes et plus. Pour un résultat optimal, laissez pousser les poils environ 5 mm avant votre séance."],
   'en': ["At the studio, hair removal is done with hot wax, followed by an exfoliating glove scrub to leave skin soft. All areas are available, individually or as reduced-price packages.",
          "Men are welcome too, with a dedicated menu: back, chest, shoulders, arms, legs and more. For the best result, let hair grow to about 5 mm before your session."],
   'pt': ["No instituto, a depilação é feita com cera quente, seguida de esfoliação com luvas esfoliantes para deixar a pele suave. Todas as zonas estão disponíveis, individualmente ou em pacotes a preço reduzido.",
          "Os homens também são bem-vindos, com uma carta própria: costas, peito, ombros, braços, pernas e mais. Para um resultado ideal, deixe os pelos crescer cerca de 5 mm antes da sessão."],
   'de': ["Im Studio erfolgt die Haarentfernung mit Warmwachs, gefolgt von einem Peeling mit Peelinghandschuhen für weiche Haut. Alle Zonen sind einzeln oder als vergünstigte Pakete erhältlich.",
          "Auch Männer sind willkommen, mit einer eigenen Preisliste: Rücken, Brust, Schultern, Arme, Beine und mehr. Für ein optimales Resultat lassen Sie die Haare vor der Sitzung etwa 5 mm wachsen."]},
  'benefits': {
   'fr': ["Cire chaude, peau douce", "Pour femmes et hommes", "Forfaits plusieurs zones à prix réduit", "Conseils contre les poils incarnés"],
   'en': ["Hot wax, soft skin", "For women and men", "Multi-area packages at a reduced price", "Tips to avoid ingrown hairs"],
   'pt': ["Cera quente, pele suave", "Para mulheres e homens", "Pacotes de várias zonas a preço reduzido", "Conselhos para evitar pelos encravados"],
   'de': ["Warmwachs, weiche Haut", "Für Frauen und Männer", "Pakete für mehrere Zonen zum reduzierten Preis", "Tipps gegen eingewachsene Haare"]},
  'groups': [('p-femmes', None), ('p-hommes', None)], 'faq': [6, 7, 0], 'care': 'c-p-epil', 'review_tag': 'epil',
  'ba': [], 'ba_alt': {}, 'service_type': 'Épilation',
 },
}
ORDER = ['hydrafacial', 'maderotherapie', 'drainage', 'epilation']
import skincare
skincare.apply(T, ORDER)


def url(key, l):
    slug = T[key]['slug'][l]
    return '/%s/' % slug if l == 'fr' else '/%s/%s/' % (l, slug)


def url_groups():
    return [{l: url(k, l) for l in LANGS} for k in ORDER]


def all_urls():
    return [url(k, l) for k in ORDER for l in LANGS]


def esc(t):
    return t.replace('&', '&amp;').replace('<', '&lt;').replace('>', '&gt;')


def home_links(s, l):
    """Links from the home page to the treatment pages: under each menu group and in the footer."""
    links = ' · '.join('<a href="%s">%s</a>' % (url(k, l), esc(T[k]['name'][l])) for k in ORDER)
    s = s.replace('<footer class="site">\n  <div class="wrap">',
                  '<footer class="site">\n  <div class="wrap">\n    <div class="tp-foot" role="navigation" aria-label="%s">%s</div>' % (UI['our'][l], links), 1)
    more = {'fr': 'En savoir plus', 'en': 'Learn more', 'pt': 'Saber mais', 'de': 'Mehr erfahren'}[l]
    soup_marks = [('hydrafacial', '<div class="panel" role="tabpanel" id="p-visage"'),
                  ('maderotherapie', '<div class="panel" role="tabpanel" id="p-corps"'),
                  ('epilation', '<div class="panel" role="tabpanel" id="p-femmes"'),
                  ('epilation', '<div class="panel" role="tabpanel" id="p-hommes"')]
    for k, mark in soup_marks:
        i = s.find(mark)
        assert i > 0, mark
        j = s.find('</h3>', i) + 5
        s = s[:j] + '\n          <a class="tp-more" href="%s">%s →</a>' % (url(k, l), more) + s[j:]
    i = s.find('<div class="panel" role="tabpanel" id="p-visage"')
    i = s.find('<div class="group">', s.find('<div class="group">', i) + 1)
    j = s.find('</h3>', i) + 5
    s = s[:j] + '\n          <a class="tp-more" href="%s">%s →</a>' % (url('skincare', l), more) + s[j:]
    # drainage group inside the body panel
    i = s.find('<div class="panel" role="tabpanel" id="p-corps"')
    i = s.find('<div class="group">', s.find('<div class="group">', i) + 1)
    j = s.find('</h3>', i) + 5
    s = s[:j] + '\n          <a class="tp-more" href="%s">%s →</a>' % (url('drainage', l), more) + s[j:]
    css = ('.tp-more{font-size:.78rem;letter-spacing:.12em;text-transform:uppercase;color:var(--gold-deep);text-decoration:none;margin:-2px 0 6px;justify-self:start}'
           '.tp-more:hover{text-decoration:underline}'
           'footer.site .tp-foot{flex-basis:100%;display:flex;flex-wrap:wrap;gap:6px 4px;font-size:.8rem}'
           'footer.site .tp-foot a{color:var(--gold-deep);text-decoration:none}footer.site .tp-foot a:hover{text-decoration:underline}')
    s = s.replace('</style>\n<title>', '</style>\n<title>', 1)
    k = s.rfind('</style>', 0, s.find('</head>'))
    s = s[:k] + css + s[k:]
    return s


def _home_parts(l):
    src = open(SRC, encoding='utf-8').read()
    split = absolutize(strip_other_langs(src, l))
    soup = BeautifulSoup(split, 'html.parser')
    css = re.findall(r'<style>(.*?)</style>', src, re.S)
    sprite = re.search(r'<svg width="0" height="0".*?</svg>', src, re.S).group(0)
    return split, soup, css, sprite


EXTRA_CSS = """
.tp-hero{background:var(--linen);border-bottom:1px solid var(--line);padding-block:0}
.tp-hero .wrap{display:grid;justify-items:center;text-align:center;gap:20px;padding-block:44px 64px}
.crumbs{font-size:.74rem;letter-spacing:.12em;text-transform:uppercase;color:var(--muted)}
.crumbs a{color:var(--muted);text-decoration:none}.crumbs a:hover{color:var(--gold-deep)}
.tp-hero h1{font-size:clamp(2.1rem,5vw,3.2rem)}
.tp-lead{font-family:var(--display);font-style:italic;font-size:clamp(1.2rem,2.4vw,1.45rem);color:var(--text);max-width:40ch;line-height:1.45}
.tp-actions{display:flex;flex-wrap:wrap;gap:12px;justify-content:center}
.tp-proof{display:flex;flex-wrap:wrap;gap:8px 18px;justify-content:center;font-size:.82rem;color:var(--muted)}
.tp-proof .stars{color:var(--gold);letter-spacing:.1em;margin-right:6px}
.tp-about{display:grid;grid-template-columns:minmax(0,1.4fr) minmax(0,1fr);gap:48px;align-items:start}
.tp-about .copy{display:grid;gap:16px}
.tp-about .copy p{color:var(--text);line-height:1.7}
.tp-benefits{list-style:none;margin:0;padding:28px;display:grid;gap:14px;background:var(--ivory);border:1px solid var(--line);border-radius:4px}
.tp-benefits li{display:flex;gap:12px;align-items:baseline;line-height:1.5}
.tp-benefits li::before{content:"";flex:none;width:7px;height:7px;border-radius:50%;background:var(--gold);transform:translateY(-2px)}
.tp-ba{display:grid;grid-template-columns:repeat(auto-fit,minmax(min(100%,420px),1fr));gap:24px}
.tp-pair{margin:0;display:grid;grid-template-columns:1fr 1fr;gap:4px;border-radius:12px;overflow:hidden;border:1px solid var(--line);background:var(--line)}
.tp-pair div{position:relative}
.tp-pair img{display:block;width:100%;height:auto;aspect-ratio:600/440;object-fit:cover}
.tp-pair span{position:absolute;left:10px;bottom:10px;background:rgba(255,255,255,.9);color:var(--gold-deep);font-size:.66rem;letter-spacing:.2em;text-transform:uppercase;padding:5px 10px;border-radius:999px}
.tp-prices{display:grid;grid-template-columns:repeat(auto-fit,minmax(min(100%,320px),1fr));gap:20px 48px;max-width:860px;margin:0 auto}
.tp-sub{font-size:.7rem;letter-spacing:.26em;text-transform:uppercase;color:var(--gold);grid-column:1/-1;margin-top:8px}
.tp-visit{display:grid;gap:10px;justify-items:center;text-align:center}
.tp-visit p{color:var(--text)}
.tp-other{display:flex;flex-wrap:wrap;gap:10px;justify-content:center}
.tp-other a{text-decoration:none;color:var(--gold-deep);border:1px solid var(--gold-soft);border-radius:999px;padding:10px 18px;font-size:.78rem;letter-spacing:.12em;text-transform:uppercase;background:var(--white)}
.tp-other a:hover{background:var(--cream)}
footer.site .tp-foot{flex-basis:100%;display:flex;flex-wrap:wrap;gap:6px 4px;font-size:.8rem}
footer.site .tp-foot a{color:var(--gold-deep);text-decoration:none}
.care [hidden]{display:block!important}
.tp-steps{list-style:none;margin:0;padding:0;display:grid;grid-template-columns:repeat(auto-fit,minmax(min(100%,260px),1fr));gap:20px;counter-reset:s}
.tp-steps li{background:var(--white);border:1px solid var(--line);border-radius:4px;padding:30px 26px;display:grid;gap:12px;align-content:start}
.tp-n{width:38px;height:38px;border-radius:50%;border:1px solid var(--gold-soft);display:grid;place-items:center;font-family:var(--display);font-size:1.2rem;color:var(--gold-deep)}
.tp-steps h3,.tp-card h3{font-size:1.35rem}
.tp-steps p,.tp-card p{color:var(--muted);line-height:1.6}
.tp-gals{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:22px}
.tp-gal{margin:0;display:grid;gap:12px}
.tp-gal img{display:block;width:100%;height:auto;aspect-ratio:4/5;object-fit:cover;border-radius:10px;border:1px solid var(--line)}
.tp-gal figcaption{font-size:.88rem;color:var(--muted);line-height:1.5;text-align:center}
@media (max-width:760px){.tp-gals{display:flex;overflow-x:auto;scroll-snap-type:x mandatory;gap:14px;padding-bottom:6px;scrollbar-width:none}.tp-gal{flex:0 0 78%;scroll-snap-align:start}}
.tp-cards{display:grid;grid-template-columns:repeat(auto-fit,minmax(min(100%,260px),1fr));gap:20px}
.tp-card{background:var(--white);border:1px solid var(--line);border-radius:4px;padding:30px 26px;display:grid;gap:10px;align-content:start}
.tp-price{font-family:var(--display);font-size:1.2rem;color:var(--gold-deep)}
@media (max-width:760px){.tp-about{grid-template-columns:1fr;gap:28px}}
"""


def build_page(key, l, parts):
    split, soup, css, sprite = parts
    t = T[key]
    urls = {x: url(key, x) for x in LANGS}
    home = HOME[l]
    name = t['name'][l]
    # header from the home page, with in-page anchors pointing back home
    header = str(soup.find('header'))
    header = re.sub(r'(<a\b[^>]*?)href="#([a-z]+)"', lambda m: '%shref="%s#%s"' % (m.group(1), home, m.group(2)), header)
    header = re.sub(r'<button([^>]*?)aria-pressed="(?:true|false)"([^>]*?)data-set="(\w\w)"([^>]*)>',
                    lambda m: '<button%saria-pressed="%s"%sdata-set="%s"%s>' % (m.group(1), 'true' if m.group(3) == l else 'false', m.group(2), m.group(3), m.group(4)), header)
    # prices
    price_html = []
    for pid, idx in t['groups']:
        panel = soup.find(id=pid)
        groups = panel.find_all('div', class_='group', recursive=False)
        if idx is not None:
            groups = [groups[idx]]
        else:
            tab = soup.find(id='t-' + pid[2:]).get_text(strip=True)
            price_html.append('<p class="tp-sub">%s</p>' % esc(UI['women' if pid == 'p-femmes' else 'men'][l]))
        for g in groups:
            for a in g.find_all('a', class_='tp-more'):
                a.decompose()
            price_html.append(str(g))
    # faq
    faq = soup.find('div', class_='faq')
    det = faq.find_all('details', recursive=False)
    faq_html = '<div class="faq">%s</div>' % ''.join(str(det[i]) for i in t['faq'])
    faq_items = [(det[i].summary.get_text(' ', strip=True), det[i].p.get_text(' ', strip=True)) for i in t['faq']]
    # aftercare
    care = soup.find(id=t['care'])
    care_html = str(care).replace(' hidden=""', '').replace(' hidden', '')
    # reviews
    rev_html = ''
    if t['review_tag']:
        arts = []
        for a in soup.find(id='avis').find_all('article', class_='review'):
            tag = a.footer.find_all('span')[-1].get_text(strip=True) if a.footer else ''
            if (t['review_tag'] == 'Hydrafacial' and 'Hydrafacial' in tag) or (t['review_tag'] == 'epil' and tag.lower().startswith(('épil', 'wax', 'depil'))):
                arts.append(str(a))
        if arts:
            note = ''
            cn = soup.find(id='avis').find('p', class_='care-note')
            if l != 'fr' and cn:
                note = str(cn)
            rev_html = '''
  <section class="band-cream">
    <div class="wrap">
      <div class="sec-head c"><span class="eyebrow c">%s</span><h2>%s</h2></div>
      <div class="reviews">%s</div>
      %s
    </div>
  </section>''' % (UI['rev'][l], UI['rev_h'][l], ''.join(arts[:3]), note)
    # before / after
    ba_html = ''
    if t['ba']:
        pairs = ''.join('<figure class="tp-pair"><div><img src="/assets/%s.jpg" alt="%s, %s" width="600" height="440" loading="lazy"><span>%s</span></div><div><img src="/assets/%s.jpg" alt="%s, %s" width="600" height="440" loading="lazy"><span>%s</span></div></figure>'
                        % (a, t['ba_alt'][l], UI['before'][l].lower(), UI['before'][l], b, t['ba_alt'][l], UI['after'][l].lower(), UI['after'][l]) for a, b in t['ba'])
        ba_html = '''
  <section class="band-cream" id="resultats">
    <div class="wrap">
      <div class="sec-head c"><span class="eyebrow c">%s</span><h2>%s</h2></div>
      <div class="tp-ba">%s</div>
      <p class="care-note">%s</p>
    </div>
  </section>''' % (UI['results'][l], UI['results_h'][l], pairs, UI['vary'][l])
    steps_html = ''
    if t.get('steps'):
        items = ''.join('<li><span class="tp-n">%d</span><h3>%s</h3><p>%s</p></li>' % (i + 1, esc(a), esc(b)) for i, (a, b) in enumerate(t['steps'][l]))
        steps_html = '''
  <section class="band-cream">
    <div class="wrap">
      <div class="sec-head c"><span class="eyebrow c">%s</span><h2>%s</h2></div>
      <ol class="tp-steps">%s</ol>
    </div>
  </section>''' % (t['steps_eyebrow'][l], esc(t['steps_h'][l]), items)
    if t.get('choose'):
        cards = ''
        for nm, pr, d, link in t['choose'][l]:
            more = ('<a class="tp-more" href="%s">%s →</a>' % (url(link, l), {'fr': 'Découvrir', 'en': 'Discover', 'pt': 'Descobrir', 'de': 'Entdecken'}[l])) if link else ''
            cards += '<div class="tp-card"><h3>%s</h3><span class="tp-price">%s</span><p>%s</p>%s</div>' % (esc(nm), esc(pr), esc(d), more)
        steps_html += '''
  <section class="band-cream">
    <div class="wrap">
      <div class="sec-head c"><span class="eyebrow c">%s</span><h2>%s</h2></div>
      <div class="tp-cards">%s</div>
    </div>
  </section>''' % (t['eyebrow'][l], esc(t['choose_h'][l]), cards)
    if t.get('gallery'):
        figs = ''.join('<figure class="tp-gal"><img src="/assets/%s" alt="%s" width="800" height="1000" loading="lazy"><figcaption>%s</figcaption></figure>' % (f, esc(alt[l]), esc(cap[l])) for f, cap, alt in t['gallery'])
        steps_html += '''
  <section class="band-white">
    <div class="wrap">
      <div class="sec-head c"><span class="eyebrow c">%s</span><h2>%s</h2></div>
      <div class="tp-gals">%s</div>
    </div>
  </section>''' % (t['gallery_eyebrow'][l], esc(t['gallery_h'][l]), figs)
    if steps_html and ba_html and not t.get('gallery'):
        ba_html = ba_html.replace('<section class="band-cream" id="resultats">', '<section class="band-white" id="resultats">')
    others = ''.join('<a href="%s">%s</a>' % (url(k, l), esc(T[k]['name'][l])) for k in ORDER if k != key)
    others += '<a href="%s#soins">%s</a>' % (home, UI['all'][l])
    foot_links = ' · '.join('<a href="%s">%s</a>' % (url(k, l), esc(T[k]['name'][l])) for k in ORDER)
    # structured data
    ld = [{
        "@context": "https://schema.org", "@type": "Service",
        "name": t['h1'][l], "serviceType": t['service_type'], "description": t['lead'][l],
        "url": SITE + urls[l], "areaServed": {"@type": "City", "name": UI['city'][l]},
        "provider": {"@type": "BeautySalon", "name": "L'Or Any Beauty", "url": SITE + "/", "telephone": "+41 76 473 58 42",
                     "address": {"@type": "PostalAddress", "streetAddress": "Rue de Lyon 6", "postalCode": "1201", "addressLocality": "Genève", "addressCountry": "CH"}},
    }, {
        "@context": "https://schema.org", "@type": "BreadcrumbList",
        "itemListElement": [{"@type": "ListItem", "position": 1, "name": UI['home'][l], "item": SITE + home},
                            {"@type": "ListItem", "position": 2, "name": name, "item": SITE + urls[l]}]}]
    title = "L'Or Any Beauty · %s" % t['h1'][l]
    desc = t['lead'][l] + {'fr': ' Rue de Lyon 6, Genève.', 'en': ' Rue de Lyon 6, Geneva.', 'pt': ' Rue de Lyon 6, Genebra.', 'de': ' Rue de Lyon 6, Genf.'}[l]
    LOC = {'fr': 'fr_CH', 'en': 'en_GB', 'pt': 'pt_PT', 'de': 'de_CH'}[l]
    og_img = SITE + ('/assets/' + t['og'] if t.get('og') else ('/assets/%s.jpg' % t['ba'][0][1] if t['ba'] else '/assets/og.jpg'))
    html = '''<!doctype html>
<html lang="%(l)s" data-lang="%(l)s">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">
<meta name="theme-color" content="#EAE4D8">
<title>%(title)s</title>
<meta name="description" content="%(desc)s">
<link rel="canonical" href="%(canon)s">
%(hreflang)s
<link rel="icon" href="/favicon.svg" type="image/svg+xml">
<link rel="apple-touch-icon" href="/assets/apple-touch-icon.png">
<meta property="og:type" content="website">
<meta property="og:site_name" content="L'Or Any Beauty">
<meta property="og:title" content="%(title)s">
<meta property="og:description" content="%(desc)s">
<meta property="og:url" content="%(canon)s">
<meta property="og:image" content="%(og_img)s">
<meta property="og:locale" content="%(loc)s">
<script type="application/ld+json">%(ld)s</script>
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Cormorant+Garamond:ital,wght@0,400;0,500;0,600;1,400;1,500&family=Jost:wght@300;400;500&display=swap">
<style>%(css0)s</style>
<style>%(css1)s%(extra)s</style>
</head>
<body>
%(sprite)s
%(header)s
<main>
  <section class="tp-hero">
    <div class="wrap">
      <div class="crumbs" role="navigation" aria-label="Breadcrumb"><a href="%(home)s">%(home_t)s</a> › <a href="%(home)s#soins">%(treat_t)s</a> › <span>%(name)s</span></div>
      <span class="eyebrow c">%(eyebrow)s</span>
      <h1>%(h1)s</h1>
      <p class="tp-lead">%(lead)s</p>
      <div class="tp-actions">
        <a class="btn btn-gold" href="%(book)s" target="_blank" rel="noopener">%(book_t)s</a>
        <a class="btn btn-line" href="#tarifs">%(see_prices)s</a>
      </div>
      <div class="tp-proof"><span><span class="stars" aria-hidden="true">★★★★★</span><b>4,9</b> · %(reviews_n)s</span><span>Rue de Lyon 6, %(city)s</span><span>%(near)s</span></div>
    </div>
  </section>

  <section class="band-white">
    <div class="wrap tp-about">
      <div class="copy"><span class="eyebrow">%(eyebrow)s</span><h2>%(about_h)s</h2>%(about)s</div>
      <div><span class="eyebrow">%(why)s</span><ul class="tp-benefits">%(benefits)s</ul></div>
    </div>
  </section>
%(steps)s
%(ba)s
  <section class="band-white" id="tarifs">
    <div class="wrap">
      <div class="sec-head c"><span class="eyebrow c">%(name)s</span><h2>%(prices_t)s</h2></div>
      <div class="tp-prices">%(prices)s</div>
      <div class="menu-foot"><a class="btn btn-gold" href="%(book)s" target="_blank" rel="noopener">%(book_t)s</a><p>%(prices_note)s</p></div>
    </div>
  </section>
%(reviews)s
  <section class="band-white">
    <div class="wrap">
      <div class="sec-head c"><span class="eyebrow c">%(care_t)s</span><h2>%(care_h)s</h2></div>
      %(care)s
    </div>
  </section>

  <section class="band-cream">
    <div class="wrap narrow">
      <div class="sec-head c"><span class="eyebrow c">FAQ</span><h2>%(faq_t)s</h2></div>
      %(faq)s
    </div>
  </section>

  <section class="band-white">
    <div class="wrap tp-visit">
      <span class="eyebrow c">%(visit_t)s</span>
      <h2>L'Or Any Beauty</h2>
      <p>Rue de Lyon 6, 1201 %(city)s · %(near)s</p>
      <p>%(hours)s</p>
      <p><a class="link" href="tel:+41764735842">+41 76 473 58 42</a> · <a class="link" href="https://www.instagram.com/lor_any.beauty" target="_blank" rel="noopener">Instagram @lor_any.beauty</a></p>
      <a class="btn btn-gold" href="%(book)s" target="_blank" rel="noopener">%(book_t)s</a>
      <span class="eyebrow c" style="margin-top:28px">%(other_t)s</span>
      <div class="tp-other">%(others)s</div>
    </div>
  </section>
</main>

<footer class="site">
  <div class="wrap">
    <div class="tp-foot" role="navigation" aria-label="%(our_t)s">%(foot_links)s</div>
    <span>© 2026 L'Or Any Beauty · %(city)s</span>
    <span>%(footer_t)s</span>
  </div>
</footer>
<script>
(function(){
  var PAGE='%(l)s', LURL=%(lurl)s;
  try{localStorage.setItem('lorany-lang',PAGE)}catch(e){}
  document.querySelectorAll('.lang button').forEach(function(b){b.addEventListener('click',function(){var l=b.dataset.set; if(l===PAGE)return; try{localStorage.setItem('lorany-lang',l)}catch(e){} location.href=LURL[l];})});
})();
</script>
</body>
</html>
''' % dict(
        l=l, title=esc(title), desc=desc.replace('"', '&quot;'), canon=SITE + urls[l], hreflang=hreflang_links(urls),
        og_img=og_img, loc=LOC, ld=json.dumps(ld, ensure_ascii=False), css0=css[0], css1=css[1], extra=EXTRA_CSS,
        sprite=sprite, header=header, home=home, home_t=UI['home'][l], treat_t=UI['treat'][l], name=esc(name),
        eyebrow=esc(t['eyebrow'][l]), h1=esc(t['h1'][l]), lead=esc(t['lead'][l]), book=BOOK, book_t=UI['book'][l],
        see_prices=UI['see_prices'][l], reviews_n=UI['reviews_n'][l], city=UI['city'][l], near=UI['near'][l],
        about_h=esc(t['about_h'][l]), about=''.join('<p>%s</p>' % esc(p) for p in t['about'][l]), why=UI['why'][l],
        benefits=''.join('<li>%s</li>' % esc(b) for b in t['benefits'][l]), ba=ba_html, steps=steps_html, prices_t=UI['prices'][l],
        prices='\n'.join(price_html), prices_note=UI['prices_note'][l], reviews=rev_html, care_t=esc(UI['care'][l]),
        care_h=esc(UI['care_h'][l]), care=care_html, faq_t=UI['faq'][l], faq=faq_html, visit_t=esc(UI['visit'][l]),
        hours=UI['hours'][l], other_t=UI['other'][l], others=others, our_t=UI['our'][l], foot_links=foot_links,
        footer_t=UI['footer'][l], lurl=json.dumps(urls))
    return html


def build_all(write):
    out = []
    for l in LANGS:
        parts = _home_parts(l)
        for k in ORDER:
            out.append(write(url(k, l), build_page(k, l, parts)))
    return out
