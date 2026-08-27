const menuButton = document.querySelector('.menu-toggle');
const navigation = document.querySelector('nav');
if (menuButton) {
  menuButton.addEventListener('click', () => navigation.classList.toggle('is-open'));
}

const translations = {
  en: {
    'Find tutors': 'Find tutors', 'Subjects & Exams': 'Subjects & Exams', 'Log in': 'Log in',
    'Log out': 'Log out', 'Join': 'Join', 'Create account': 'Create account', 'Join as student': 'Join as student', 'Teach with us': 'Teach with us',
    'Become a tutor': 'Become a tutor',
    'Toggle night mode': 'Toggle night mode', 'Language': 'Language', 'Student': 'Student',
    'Lecturer': 'Lecturer', 'Welcome to TutorConnect': 'Welcome to TutorConnect',
    'What brings you here today?': 'What brings you here today?', 'Start as Student': 'Start as Student',
    'Register as Lecturer': 'Register as Lecturer', 'browse tutors': 'browse tutors',
    'Already have an account?': 'Already have an account?', 'Back to tutors': 'Back to tutors',
    'VERIFIED TUTOR': 'VERIFIED TUTOR', 'Request a session': 'Request a session', 'Your name': 'Your name',
    'Email address': 'Email address', 'Preferred date': 'Preferred date',
    'What would you like help with?': 'What would you like help with?',
    'Tell the tutor a little about your goals...': 'Tell the tutor a little about your goals...',
    'Send booking request': 'Send booking request', 'No payment is taken until your tutor confirms.': 'No payment is taken until your tutor confirms.',
    'Prefer WhatsApp?': 'Prefer WhatsApp?', 'Chat on WhatsApp': 'Chat on WhatsApp'
  },
  fr: {
    'Find tutors': 'Trouver un tuteur', 'Subjects & Exams': 'Matières et examens', 'Log in': 'Se connecter',
    'Log out': 'Se déconnecter', 'Join': 'S’inscrire', 'Create account': 'Créer un compte', 'Join as student': 'S’inscrire comme étudiant', 'Teach with us': 'Devenir tuteur',
    'Become a tutor': 'Devenir tuteur',
    'Toggle night mode': 'Activer le mode nuit', 'Language': 'Langue', 'Student': 'Étudiant',
    'Lecturer': 'Tuteur', 'Welcome to TutorConnect': 'Bienvenue sur TutorConnect',
    'What brings you here today?': 'Que recherchez-vous aujourd’hui ?', 'Start as Student': 'Commencer comme étudiant',
    'Register as Lecturer': 'S’inscrire comme tuteur', 'browse tutors': 'voir les tuteurs',
    'Already have an account?': 'Vous avez déjà un compte ?', 'Back to tutors': 'Retour aux tuteurs',
    'VERIFIED TUTOR': 'TUTEUR VÉRIFIÉ', 'Request a session': 'Demander une séance', 'Your name': 'Votre nom',
    'Email address': 'Adresse e-mail', 'Preferred date': 'Date souhaitée',
    'What would you like help with?': 'De quoi avez-vous besoin ?',
    'Tell the tutor a little about your goals...': 'Parlez au tuteur de vos objectifs...',
    'Send booking request': 'Envoyer la demande', 'No payment is taken until your tutor confirms.': 'Aucun paiement avant la confirmation du tuteur.',
    'Prefer WhatsApp?': 'Vous préférez WhatsApp ?', 'Chat on WhatsApp': 'Discuter sur WhatsApp'
  }
};

Object.assign(translations.en, {
  'LOCAL LEARNING, MADE PERSONAL': 'LOCAL LEARNING, MADE PERSONAL',
  'The right tutor can change everything.': 'The right tutor can change everything.',
  'Meet trusted tutors in your neighbourhood, chosen around your subject, level and learning goals.': 'Meet trusted tutors in your neighbourhood, chosen around your subject, level and learning goals.',
  'What do you want to learn?': 'What do you want to learn?', 'Any subject': 'Any subject', 'Level': 'Level', 'Any level': 'Any level',
  'Neighbourhood': 'Neighbourhood', 'e.g. Avondale': 'e.g. Avondale', 'Find my tutor': 'Find my tutor', 'Built on trust': 'Built on trust',
  'Vetted local tutors': 'Vetted local tutors', 'Honest student ratings': 'Honest student ratings', 'Flexible, simple booking': 'Flexible, simple booking',
  'A GREAT PLACE TO START': 'A GREAT PLACE TO START', 'Popular near you': 'Popular near you', 'View all tutors': 'View all tutors',
  'HOW IT WORKS': 'HOW IT WORKS', 'Learning that fits real life.': 'Learning that fits real life.', 'Tell us what you need': 'Tell us what you need',
  'Meet your match': 'Meet your match', 'Book with confidence': 'Book with confidence', 'Search by subject, level and location.': 'Search by subject, level and location.',
  'Compare experience, ratings and rates.': 'Compare experience, ratings and rates.', 'Send a request and start learning.': 'Send a request and start learning.',
  'Find your person.': 'Find your person.', 'Vetted tutors, close to home and ready to help.': 'Vetted tutors, close to home and ready to help.',
  'Search tutors': 'Search tutors', 'All levels': 'All levels', 'No tutors found': 'No tutors found', 'Try a wider search or another neighbourhood.': 'Try a wider search or another neighbourhood.',
  'Clear filters': 'Clear filters', 'Book a session': 'Book a session', 'View profile': 'View profile', 'START LEARNING': 'START LEARNING',
  'Create your student account.': 'Create your student account.', 'Full name': 'Full name', 'Password': 'Password', 'Create account': 'Create account',
  'Are you a lecturer?': 'Are you a lecturer?', 'Register to teach': 'Register to teach', 'TEACH IN CAMEROON': 'TEACH IN CAMEROON',
  'Put your expertise to work.': 'Put your expertise to work.', 'Lecturer profile': 'Lecturer profile', 'WhatsApp phone number': 'WhatsApp phone number',
  'Availability': 'Availability', 'Submit for review': 'Submit for review', 'WELCOME BACK': 'WELCOME BACK'
});

Object.assign(translations.fr, {
  'LOCAL LEARNING, MADE PERSONAL': 'APPRENDRE LOCALEMENT, PERSONNELLEMENT', 'The right tutor can change everything.': 'Le bon tuteur peut tout changer.',
  'Meet trusted tutors in your neighbourhood, chosen around your subject, level and learning goals.': 'Trouvez des tuteurs de confiance selon votre matière, votre niveau et vos objectifs.',
  'What do you want to learn?': 'Que voulez-vous apprendre ?', 'Any subject': 'Toutes les matières', 'Level': 'Niveau', 'Any level': 'Tous les niveaux',
  'Neighbourhood': 'Quartier', 'e.g. Avondale': 'ex. Avondale', 'Find my tutor': 'Trouver mon tuteur', 'Built on trust': 'La confiance avant tout',
  'Vetted local tutors': 'Tuteurs locaux vérifiés', 'Honest student ratings': 'Évaluations honnêtes', 'Flexible, simple booking': 'Réservation simple et flexible',
  'A GREAT PLACE TO START': 'UN BON POINT DE DÉPART', 'Popular near you': 'Populaires près de chez vous', 'View all tutors': 'Voir tous les tuteurs',
  'HOW IT WORKS': 'COMMENT ÇA MARCHE', 'Learning that fits real life.': 'Un apprentissage adapté à votre quotidien.', 'Tell us what you need': 'Dites-nous vos besoins',
  'Meet your match': 'Trouvez votre tuteur', 'Book with confidence': 'Réservez en toute confiance', 'Search by subject, level and location.': 'Recherchez par matière, niveau et localisation.',
  'Compare experience, ratings and rates.': 'Comparez expérience, évaluations et tarifs.', 'Send a request and start learning.': 'Envoyez une demande et commencez à apprendre.',
  'Find your person.': 'Trouvez la personne idéale.', 'Vetted tutors, close to home and ready to help.': 'Des tuteurs vérifiés, proches de chez vous.',
  'Search tutors': 'Rechercher', 'All levels': 'Tous les niveaux', 'No tutors found': 'Aucun tuteur trouvé', 'Try a wider search or another neighbourhood.': 'Essayez une recherche plus large ou un autre quartier.',
  'Clear filters': 'Effacer les filtres', 'Book a session': 'Réserver une séance', 'View profile': 'Voir le profil', 'START LEARNING': 'COMMENCEZ À APPRENDRE',
  'Create your student account.': 'Créez votre compte étudiant.', 'Full name': 'Nom complet', 'Password': 'Mot de passe', 'Create account': 'Créer un compte',
  'Are you a lecturer?': 'Vous êtes tuteur ?', 'Register to teach': 'S’inscrire pour enseigner', 'TEACH IN CAMEROON': 'ENSEIGNEZ AU CAMEROUN',
  'Put your expertise to work.': 'Mettez votre expertise au service des autres.', 'Lecturer profile': 'Profil du tuteur', 'WhatsApp phone number': 'Numéro WhatsApp',
  'Availability': 'Disponibilité', 'Submit for review': 'Envoyer pour vérification', 'WELCOME BACK': 'BON RETOUR'
});

const originalTextNodes = new Map();

function rememberStaticText() {
  const walker = document.createTreeWalker(document.body, NodeFilter.SHOW_TEXT);
  let node;
  while ((node = walker.nextNode())) {
    const key = node.nodeValue.trim();
    if (key && translations.en[key]) originalTextNodes.set(node, key);
  }
  document.querySelectorAll('input, textarea').forEach((element) => {
    if (element.placeholder && translations.en[element.placeholder]) element.dataset.placeholderKey = element.placeholder;
  });
}

function translatePage(language) {
  document.documentElement.lang = language;
  rememberStaticText();
  document.querySelectorAll('nav a, .welcome-footer a').forEach((element) => {
    const key = element.textContent.trim();
    if (!element.dataset.i18n && translations.en[key]) element.dataset.i18n = key;
  });
  document.querySelectorAll('[data-i18n]').forEach((element) => {
    const key = element.dataset.i18n;
    if (!translations[language][key]) return;
    if (element.matches('input, textarea, select')) element.placeholder = translations[language][key];
    else element.textContent = translations[language][key];
  });
  originalTextNodes.forEach((key, node) => {
    if (node.isConnected && !node.parentElement.closest('.site-tools')) {
      node.nodeValue = node.nodeValue.replace(node.nodeValue.trim(), translations[language][key]);
    }
  });
  document.querySelectorAll('input, textarea').forEach((element) => {
    const key = element.dataset.placeholderKey;
    if (key && translations[language][key]) element.placeholder = translations[language][key];
  });
  document.querySelectorAll('option').forEach((option) => {
    const key = option.dataset.translationKey || option.textContent.trim();
    if (translations.en[key]) {
      option.dataset.translationKey = key;
      option.textContent = translations[language][key];
    }
  });
  document.querySelectorAll('.site-tools select').forEach((select) => { select.value = language; });
}

function addSiteTools() {
  const host = document.querySelector('.topbar nav') || document.querySelector('.welcome-header');
  if (!host || document.querySelector('.site-tools')) return;
  const tools = document.createElement('div');
  tools.className = 'site-tools';
  tools.innerHTML = '<button type="button" class="theme-toggle" aria-label="Toggle night mode">☾</button><select aria-label="Language"><option value="en">EN</option><option value="fr">FR</option></select>';
  host.appendChild(tools);
  const savedTheme = localStorage.getItem('tutorconnect-theme') || 'day';
  const savedLanguage = localStorage.getItem('tutorconnect-language') || 'en';
  document.documentElement.dataset.theme = savedTheme === 'night' ? 'night' : 'day';
  tools.querySelector('.theme-toggle').textContent = savedTheme === 'night' ? '☀' : '☾';
  tools.querySelector('.theme-toggle').addEventListener('click', () => {
    const night = document.documentElement.dataset.theme !== 'night';
    document.documentElement.dataset.theme = night ? 'night' : 'day';
    tools.querySelector('.theme-toggle').textContent = night ? '☀' : '☾';
    localStorage.setItem('tutorconnect-theme', night ? 'night' : 'day');
  });
  tools.querySelector('select').addEventListener('change', (event) => {
    localStorage.setItem('tutorconnect-language', event.target.value);
    translatePage(event.target.value);
  });
  translatePage(savedLanguage);
}

addSiteTools();
