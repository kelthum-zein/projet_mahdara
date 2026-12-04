// Modele Rapport — convertit le JSON venant du Backend en objet Dart
class Rapport {
  final int idRapport;
  final int idEleve;
  final int mois;
  final int annee;
  final double? tauxPresence;
  final int? hizbDebutMois;
  final int? thumDebutMois;
  final int? hizbFinMois;
  final int? thumFinMois;
  final double? nombreThumsMemorises;
  final String? evaluations;
  final String? commentaire;

  Rapport({
    required this.idRapport,
    required this.idEleve,
    required this.mois,
    required this.annee,
    this.tauxPresence,
    this.hizbDebutMois,
    this.thumDebutMois,
    this.hizbFinMois,
    this.thumFinMois,
    this.nombreThumsMemorises,
    this.evaluations,
    this.commentaire,
  });

  // Convertir JSON → Rapport
  factory Rapport.fromJson(Map<String, dynamic> json) {
    return Rapport(
      idRapport: json['id_rapport'],
      idEleve: json['id_eleve'],
      mois: json['mois'],
      annee: json['annee'],
      tauxPresence: json['taux_presence']?.toDouble(),
      hizbDebutMois: json['hizb_debut_mois'],
      thumDebutMois: json['thum_debut_mois'],
      hizbFinMois: json['hizb_fin_mois'],
      thumFinMois: json['thum_fin_mois'],
      nombreThumsMemorises: json['nombre_thums_memorises']?.toDouble(),
      evaluations: json['evaluations'],
      commentaire: json['commentaire'],
    );
  }

  // Convertir Rapport → JSON
  Map<String, dynamic> toJson() {
    return {
      'id_rapport': idRapport,
      'id_eleve': idEleve,
      'mois': mois,
      'annee': annee,
      'taux_presence': tauxPresence,
      'hizb_debut_mois': hizbDebutMois,
      'thum_debut_mois': thumDebutMois,
      'hizb_fin_mois': hizbFinMois,
      'thum_fin_mois': thumFinMois,
      'nombre_thums_memorises': nombreThumsMemorises,
      'evaluations': evaluations,
      'commentaire': commentaire,
    };
  }
}
