// Modele Evaluation — convertit le JSON venant du Backend en objet Dart
class Evaluation {
  final int idEvaluation;
  final int idEleve;
  final String dateEvaluation;
  final int? idHizbEvalue;
  final int? thumDebutEvalue;
  final int? thumFinEvalue;
  final String? score;
  final String? commentaire;

  Evaluation({
    required this.idEvaluation,
    required this.idEleve,
    required this.dateEvaluation,
    this.idHizbEvalue,
    this.thumDebutEvalue,
    this.thumFinEvalue,
    this.score,
    this.commentaire,
  });

  // Convertir JSON → Evaluation
  factory Evaluation.fromJson(Map<String, dynamic> json) {
    return Evaluation(
      idEvaluation: json['id_evaluation'],
      idEleve: json['id_eleve'],
      dateEvaluation: json['date_evaluation'],
      idHizbEvalue: json['id_hizb_evalue'],
      thumDebutEvalue: json['thum_debut_evalue'],
      thumFinEvalue: json['thum_fin_evalue'],
      score: json['score'],
      commentaire: json['commentaire'],
    );
  }

  // Convertir Evaluation → JSON
  Map<String, dynamic> toJson() {
    return {
      'id_evaluation': idEvaluation,
      'id_eleve': idEleve,
      'date_evaluation': dateEvaluation,
      'id_hizb_evalue': idHizbEvalue,
      'thum_debut_evalue': thumDebutEvalue,
      'thum_fin_evalue': thumFinEvalue,
      'score': score,
      'commentaire': commentaire,
    };
  }
}