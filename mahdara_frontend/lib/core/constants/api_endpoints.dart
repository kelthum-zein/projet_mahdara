// core/constants.dart
// URLs et endpoints de l'API

class ApiEndpoints {
  //static const String baseUrl = 'http://10.0.2.2:8000/';
  static const String baseUrl = 'http://localhost:8000/';
    //static const String baseUrl = 'http://127.0.0.1:8000/';

  // -----------------------------------------------
  // Auth
  // -----------------------------------------------
  static const String login = 'auth/login';

  // -----------------------------------------------
  // Teacher - Eleves
  // -----------------------------------------------
  static const String teacherEleves = 'teacher/eleves';
  static String teacherEleveById(int id) => 'teacher/eleves/$id';
  static String teacherProgressionCible(int id) =>
      'teacher/eleves/$id/progression-cible';

  // -----------------------------------------------
  // Teacher - Presence
  // -----------------------------------------------
  static const String teacherPresence = 'teacher/presence';
  static String teacherPresenceById(int id) => 'teacher/presence/$id';
  static const String teacherPresents = 'teacher/presences/presents';

  // -----------------------------------------------
  // Teacher - Progression
  // -----------------------------------------------
  static const String teacherProgression = 'teacher/progression';
  static String teacherProgressionById(int id) => 'teacher/progression/$id';
  static String teacherProgressionByEleve(int id) =>
      'teacher/progression/$id';
  static String teacherDerniereProgression(int id) =>
      'teacher/progression/$id/derniere';

  // -----------------------------------------------
  // Teacher - Evaluations
  // -----------------------------------------------
  static const String teacherEvaluations = 'teacher/evaluations';
  static String teacherEvaluationsByEleve(int id) =>
      'teacher/evaluations/$id';

  // -----------------------------------------------
  // Teacher - Rapports
  // -----------------------------------------------
  static String teacherRapports(int id) => 'teacher/rapports/$id';
  static String teacherRapportMensuel(int id, int mois, int annee) =>
      'teacher/rapports/$id/$mois/$annee';

  // -----------------------------------------------
  // Teacher - Notifications
  // -----------------------------------------------
  static const String teacherNotifications = 'teacher/notifications';
  static String teacherNotificationLue(int id) =>
      'teacher/notifications/$id/lue';
  static const String teacherToutesNotificationsLues =
      'teacher/notifications/toutes-lues';

  // -----------------------------------------------
  // Parent - Enfants
  // -----------------------------------------------
  static const String parentEnfants = 'parent/enfants';
  static String parentProgression(int id) =>
      'parent/enfant/$id/progression';
  static String parentPresences(int id) => 'parent/enfant/$id/presences';
  static String parentEvaluations(int id) =>
      'parent/enfant/$id/evaluations';
  static String parentRapport(int id, int mois, int annee) =>
      'parent/enfant/$id/rapports/$mois/$annee';

  // -----------------------------------------------
  // Parent - Paiements
  // -----------------------------------------------
  static const String parentPaiements = 'parent/paiements';

  // -----------------------------------------------
  // Parent - Contributions
  // -----------------------------------------------
  static const String parentContributions = 'parent/contributions';

  // -----------------------------------------------
  // Parent - Notifications
  // -----------------------------------------------
  static const String parentNotifications = 'parent/notifications';
  static String parentNotificationLue(int id) =>
      'parent/notifications/$id/lue';
  static const String parentToutesNotificationsLues =
      'parent/notifications/toutes-lues';

  // -----------------------------------------------
  // Admin - Eleves
  // -----------------------------------------------
  static const String adminEleves = 'admin/eleves';
  static String adminEleveById(int id) => 'admin/eleves/$id';

  // -----------------------------------------------
  // Admin - Enseignants
  // -----------------------------------------------
  static const String adminEnseignants = 'admin/enseignants';
  static String adminEnseignantById(int id) => 'admin/enseignants/$id';
  static const String adminDeleguer = 'admin/enseignants/deleguer';

  // -----------------------------------------------
  // Admin - Paiements
  // -----------------------------------------------
  static const String adminPaiements = 'admin/paiements';

  // -----------------------------------------------
  // Admin - Contributions
  // -----------------------------------------------
  static const String adminContributions = 'admin/contributions';

  // -----------------------------------------------
  // Admin - Rapports
  // -----------------------------------------------
  static const String adminRapports = 'admin/rapports';

  // -----------------------------------------------
  // Admin - Notifications
  // -----------------------------------------------
  static const String adminNotifications = 'admin/notifications/send';

  // -----------------------------------------------
  // Admin - Dashboard
  // -----------------------------------------------
  static const String adminDashboard = 'admin/dashboard';
}