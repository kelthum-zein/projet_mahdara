// core/token_service.dart
// Service de gestion du token JWT pour tous les utilisateurs

import 'package:flutter/foundation.dart';

class TokenService {
  // Stock du token en memoire
  static String? _token;
  static String? _role;
  static String? _nom;
  static int? _id;

  // -----------------------------------------------
  // Sauvegarder les donnees apres login
  // -----------------------------------------------
  static void saveSession({
    required String token,
    required String role,
    required String nom,
    required int id,
  }) {
    _token = token;
    _role = role;
    _nom = nom;
    _id = id;
  }

  // -----------------------------------------------
  // Recuperer le token
  // -----------------------------------------------
  static String? getToken() => _token;

  // -----------------------------------------------
  // Recuperer le role
  // -----------------------------------------------
  static String? getRole() => _role;

  // -----------------------------------------------
  // Recuperer le nom
  // -----------------------------------------------
  static String? getNom() => _nom;

  // -----------------------------------------------
  // Recuperer l'ID utilisateur
  // -----------------------------------------------
  static int? getId() => _id;

  // -----------------------------------------------
  // Verifier si l'utilisateur est connecte
  // -----------------------------------------------
  static bool isLoggedIn() => _token != null;

  // -----------------------------------------------
  // Supprimer la session (deconnexion)
  // -----------------------------------------------
  static void clearSession() {
    _token = null;
    _role = null;
    _nom = null;
    _id = null;
  }
}