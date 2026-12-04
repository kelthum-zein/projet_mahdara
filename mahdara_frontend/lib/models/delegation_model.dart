// Modele Delegation — convertit le JSON venant du Backend en objet Dart
class Delegation {
  final int idDelegation;
  final int idEnseignantPrincipal;
  final int idEnseignantDelegue;
  final String dateDebut;
  final String? dateFin;
  final int actif;

  Delegation({
    required this.idDelegation,
    required this.idEnseignantPrincipal,
    required this.idEnseignantDelegue,
    required this.dateDebut,
    this.dateFin,
    required this.actif,
  });

  // Convertir JSON → Delegation
  factory Delegation.fromJson(Map<String, dynamic> json) {
    return Delegation(
      idDelegation: json['id_delegation'],
      idEnseignantPrincipal: json['id_enseignant_principal'],
      idEnseignantDelegue: json['id_enseignant_delegue'],
      dateDebut: json['date_debut'],
      dateFin: json['date_fin'],
      actif: json['actif'],
    );
  }

  // Convertir Delegation → JSON
  Map<String, dynamic> toJson() {
    return {
      'id_delegation': idDelegation,
      'id_enseignant_principal': idEnseignantPrincipal,
      'id_enseignant_delegue': idEnseignantDelegue,
      'date_debut': dateDebut,
      'date_fin': dateFin,
      'actif': actif,
    };
  }
}
