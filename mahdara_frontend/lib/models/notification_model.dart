// Modele Notification — convertit le JSON venant du Backend en objet Dart
class Notification {
  final int idNotification;
  final int idUtilisateur;
  final String titre;
  final String message;
  final String type;
  final bool lu;
  final String dateCreation;

  Notification({
    required this.idNotification,
    required this.idUtilisateur,
    required this.titre,
    required this.message,
    required this.type,
    required this.lu,
    required this.dateCreation,
  });

  // Convertir JSON → Notification
  factory Notification.fromJson(Map<String, dynamic> json) {
    return Notification(
      idNotification: json['id_notification'],
      idUtilisateur: json['id_utilisateur'],
      titre: json['titre'],
      message: json['message'],
      type: json['type'],
      lu: json['lu'] == 1,
      dateCreation: json['date_creation'],
    );
  }

  // Convertir Notification → JSON
  Map<String, dynamic> toJson() {
    return {
      'id_notification': idNotification,
      'id_utilisateur': idUtilisateur,
      'titre': titre,
      'message': message,
      'type': type,
      'lu': lu ? 1 : 0,
      'date_creation': dateCreation,
    };
  }
}
