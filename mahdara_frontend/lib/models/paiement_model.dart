// Modele Paiement — convertit le JSON venant du Backend en objet Dart
class Paiement {
  final int idPaiement;
  final int idEleve;
  final int mois;
  final int annee;
  final double montant;
  final String statut;
  final String? modePaiement;
  final String? datePaiement;

  Paiement({
    required this.idPaiement,
    required this.idEleve,
    required this.mois,
    required this.annee,
    required this.montant,
    required this.statut,
    this.modePaiement,
    this.datePaiement,
  });

  // Convertir JSON → Paiement
  factory Paiement.fromJson(Map<String, dynamic> json) {
    return Paiement(
      idPaiement: json['id_paiement'],
      idEleve: json['id_eleve'],
      mois: json['mois'],
      annee: json['annee'],
      montant: json['montant'].toDouble(),
      statut: json['statut'],
      modePaiement: json['mode_paiement'],
      datePaiement: json['date_paiement'],
    );
  }

  // Convertir Paiement → JSON
  Map<String, dynamic> toJson() {
    return {
      'id_paiement': idPaiement,
      'id_eleve': idEleve,
      'mois': mois,
      'annee': annee,
      'montant': montant,
      'statut': statut,
      'mode_paiement': modePaiement,
      'date_paiement': datePaiement,
    };
  }
}
