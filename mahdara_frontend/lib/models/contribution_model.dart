// Modele Contribution — convertit le JSON venant du Backend en objet Dart
class Contribution {
  final int idContribution;
  final int? idUtilisateur;
  final String typeDon;
  final double montant;
  final String? numeroTransfert;
  final String? messageRemerciement;
  final String dateContribution;
  final String statut;
  final String? commentaire;

  Contribution({
    required this.idContribution,
    this.idUtilisateur,
    required this.typeDon,
    required this.montant,
    this.numeroTransfert,
    this.messageRemerciement,
    required this.dateContribution,
    required this.statut,
    this.commentaire,
  });

  // Convertir JSON → Contribution
  factory Contribution.fromJson(Map<String, dynamic> json) {
    return Contribution(
      idContribution: json['id_contribution'],
      idUtilisateur: json['id_utilisateur'],
      typeDon: json['type_don'],
      montant: json['montant'].toDouble(),
      numeroTransfert: json['numero_transfert'],
      messageRemerciement: json['message_remerciement'],
      dateContribution: json['date_contribution'],
      statut: json['statut'],
      commentaire: json['commentaire'],
    );
  }

  // Convertir Contribution → JSON
  Map<String, dynamic> toJson() {
    return {
      'id_contribution': idContribution,
      'id_utilisateur': idUtilisateur,
      'type_don': typeDon,
      'montant': montant,
      'numero_transfert': numeroTransfert,
      'message_remerciement': messageRemerciement,
      'date_contribution': dateContribution,
      'statut': statut,
      'commentaire': commentaire,
    };
  }
}
