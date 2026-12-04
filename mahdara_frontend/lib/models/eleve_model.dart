// Modele Eleve — convertit le JSON venant du Backend en objet Dart
class Eleve {
  final int idEleve;
  final String nom;
  final String niveau;
  final int hizbActuel;
  final int thumActuel;
  final double progressionCible;

  Eleve({
    required this.idEleve,
    required this.nom,
    required this.niveau,
    required this.hizbActuel,
    required this.thumActuel,
    required this.progressionCible,
  });

  // Convertir JSON → Eleve
  factory Eleve.fromJson(Map<String, dynamic> json) {
    return Eleve(
      idEleve: json['id_eleve'],
      nom: json['nom'],
      niveau: json['niveau'],
      hizbActuel: json['hizb_actuel'],
      thumActuel: json['thum_actuel'],
      progressionCible: json['progression_cible'].toDouble(),
    );
  }

  // Convertir Eleve → JSON
  Map<String, dynamic> toJson() {
    return {
      'id_eleve': idEleve,
      'nom': nom,
      'niveau': niveau,
      'hizb_actuel': hizbActuel,
      'thum_actuel': thumActuel,
      'progression_cible': progressionCible,
    };
  }
}
