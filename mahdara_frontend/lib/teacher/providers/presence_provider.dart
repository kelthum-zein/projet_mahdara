// teacher/providers/presence_provider.dart
// Gestion de l'état de la présence pour l'enseignant

import 'package:flutter/material.dart';
import '../../core/api_service.dart';
import '../../core/token_service.dart';
import '../../core/constants/api_endpoints.dart';

class PresenceProvider extends ChangeNotifier {
  // -----------------------------------------------
  // Variables d'état
  // -----------------------------------------------
  List<dynamic> _eleves = [];
  List<dynamic> _presences = [];
  List<dynamic> _presents = [];
  bool _isLoading = false;
  String? _errorMessage;

  // -----------------------------------------------
  // Getters
  // -----------------------------------------------
  List<dynamic> get eleves => _eleves;
  List<dynamic> get presences => _presences;
  List<dynamic> get presents => _presents;
  bool get isLoading => _isLoading;
  String? get errorMessage => _errorMessage;

  // -----------------------------------------------
  // Recuperer les eleves de l'enseignant
  // -----------------------------------------------
  Future<void> fetchEleves() async {
    _isLoading = true;
    _errorMessage = null;
    notifyListeners();

    try {
      final token = TokenService.getToken()!;
      final response = await ApiService.get(
        ApiEndpoints.teacherEleves,
        token,
      );
      _eleves = response;
    } catch (e) {
      _errorMessage = 'Erreur lors du chargement des élèves';
    }

    _isLoading = false;
    notifyListeners();
  }

  // -----------------------------------------------
  // Recuperer les presences par date
  // -----------------------------------------------
  Future<void> fetchPresencesByDate(String date) async {
    _isLoading = true;
    _errorMessage = null;
    notifyListeners();

    try {
      final token = TokenService.getToken()!;
      final response = await ApiService.get(
        '${ApiEndpoints.teacherPresence}?date_presence=$date',
        token,
      );
      _presences = response;
    } catch (e) {
      _errorMessage = 'Erreur lors du chargement des présences';
    }

    _isLoading = false;
    notifyListeners();
  }

  // -----------------------------------------------
  // Recuperer les eleves presents par date
  // -----------------------------------------------
  Future<void> fetchPresentsByDate(String date) async {
    _isLoading = true;
    _errorMessage = null;
    notifyListeners();

    try {
      final token = TokenService.getToken()!;
      final response = await ApiService.get(
        '${ApiEndpoints.teacherPresents}?date_presence=$date',
        token,
      );
      _presents = response;
    } catch (e) {
      _errorMessage = 'Erreur lors du chargement des élèves présents';
    }

    _isLoading = false;
    notifyListeners();
  }

  // -----------------------------------------------
  // Enregistrer la presence d'un eleve
  // -----------------------------------------------
  Future<bool> enregistrerPresence({
    required int idEleve,
    required String date,
    required String etat,
  }) async {
    _isLoading = true;
    _errorMessage = null;
    notifyListeners();

    try {
      final token = TokenService.getToken()!;
      await ApiService.post(
        ApiEndpoints.teacherPresence,
        {
          'id_eleve': idEleve,
          'date_presence': date,
          'etat': etat,
        },
        token: token,
      );

      // Rafraichir la liste
      await fetchPresencesByDate(date);

      _isLoading = false;
      notifyListeners();
      return true;
    } catch (e) {
      _errorMessage = 'Erreur lors de l\'enregistrement de la présence';
      _isLoading = false;
      notifyListeners();
      return false;
    }
  }

  // -----------------------------------------------
  // Modifier la presence d'un eleve
  // -----------------------------------------------
  Future<bool> modifierPresence({
    required int idPresence,
    required String etat,
    String? justification,
    required String date,
  }) async {
    _isLoading = true;
    _errorMessage = null;
    notifyListeners();

    try {
      final token = TokenService.getToken()!;
      await ApiService.put(
        ApiEndpoints.teacherPresenceById(idPresence),
        {
          'etat': etat,
          if (justification != null) 'justification': justification,
        },
        token,
      );

      // Rafraichir la liste
      await fetchPresencesByDate(date);

      _isLoading = false;
      notifyListeners();
      return true;
    } catch (e) {
      _errorMessage = 'Erreur lors de la modification de la présence';
      _isLoading = false;
      notifyListeners();
      return false;
    }
  }

  // -----------------------------------------------
  // Vider les erreurs
  // -----------------------------------------------
  void clearError() {
    _errorMessage = null;
    notifyListeners();
  }
}