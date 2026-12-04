// Modele Utilisateur — convertit le JSON venant du Backend en objet Dart
class Utilisateur {
  final int idUtilisateur;
  final String nom;
  final String email;
  final String role;
  final String? telephone;
  final int actif;

  Utilisateur({
    required this.idUtilisateur,
    required this.nom,
    required this.email,
    required this.role,
    this.telephone,
    required this.actif,
  });

  // Convertir JSON → Utilisateur
  factory Utilisateur.fromJson(Map<String, dynamic> json) {
    return Utilisateur(
      idUtilisateur: json['id_utilisateur'],
      nom: json['nom'],
      email: json['email'],
      role: json['role'],
      telephone: json['telephone'],
      actif: json['actif'],
    );
  }

  // Convertir Utilisateur → JSON
  Map<String, dynamic> toJson() {
    return {
      'id_utilisateur': idUtilisateur,
      'nom': nom,
      'email': email,
      'role': role,
      'telephone': telephone,
      'actif': actif,
    };
  }
}
