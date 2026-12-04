// Modele Presence — convertit le JSON venant du Backend en objet Dart
class Presence {
  final int idPresence;
  final int idEleve;
  final String datePresence;
  final String etat;
  final String? justification;

  Presence({
    required this.idPresence,
    required this.idEleve,
    required this.datePresence,
    required this.etat,
    this.justification,
  });

  // Convertir JSON → Presence
  factory Presence.fromJson(Map<String, dynamic> json) {
    return Presence(
      idPresence: json['id_presence'],
      idEleve: json['id_eleve'],
      datePresence: json['date_presence'],
      etat: json['etat'],
      justification: json['justification'],
    );
  }

  // Convertir Presence → JSON
  Map<String, dynamic> toJson() {
    return {
      'id_presence': idPresence,
      'id_eleve': idEleve,
      'date_presence': datePresence,
      'etat': etat,
      'justification': justification,
    };
  }
}
