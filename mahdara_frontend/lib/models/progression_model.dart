// Modele Progression — convertit le JSON venant du Backend en objet Dart
class Progression {
  final int idProgression;
  final int idEleve;
  final String dateProgression;
  final String typeProgression;
  final int idHizbDebut;
  final int thumDebut;
  final int idHizbFin;
  final int thumFin;
  final String? commentaire;

  Progression({
    required this.idProgression,
    required this.idEleve,
    required this.dateProgression,
    required this.typeProgression,
    required this.idHizbDebut,
    required this.thumDebut,
    required this.idHizbFin,
    required this.thumFin,
    this.commentaire,
  });

  // Convertir JSON → Progression
  factory Progression.fromJson(Map<String, dynamic> json) {
    return Progression(
      idProgression: json['id_progression'],
      idEleve: json['id_eleve'],
      dateProgression: json['date_progression'],
      typeProgression: json['type_progression'],
      idHizbDebut: json['id_hizb_debut'],
      thumDebut: json['thum_debut'],
      idHizbFin: json['id_hizb_fin'],
      thumFin: json['thum_fin'],
      commentaire: json['commentaire'],
    );
  }

  // Convertir Progression → JSON
  Map<String, dynamic> toJson() {
    return {
      'id_progression': idProgression,
      'id_eleve': idEleve,
      'date_progression': dateProgression,
      'type_progression': typeProgression,
      'id_hizb_debut': idHizbDebut,
      'thum_debut': thumDebut,
      'id_hizb_fin': idHizbFin,
      'thum_fin': thumFin,
      'commentaire': commentaire,
    };
  }
}
