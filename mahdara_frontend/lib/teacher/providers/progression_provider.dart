// teacher/providers/progression_provider.dart
// Gestion de l'état de la progression pour l'enseignant

import 'package:flutter/material.dart';
import '../../core/api_service.dart';
import '../../core/token_service.dart';
import '../../core/constants/api_endpoints.dart';

class ProgressionProvider extends ChangeNotifier {
  // -----------------------------------------------
  // Variables d'état
  // -----------------------------------------------
  List<dynamic> _progressions = [];
  List<dynamic> _evaluations = [];
  dynamic _derniereProgression;
  bool _isLoading = false;
  String? _errorMessage;

  // -----------------------------------------------
  // Getters
  // -----------------------------------------------
  List<dynamic> get progressions => _progressions;
  List<dynamic> get evaluations => _evaluations;
  dynamic get derniereProgression => _derniereProgression;
  bool get isLoading => _isLoading;
  String? get errorMessage => _errorMessage;

  // -----------------------------------------------
  // Recuperer les progressions d'un eleve
  // -----------------------------------------------
  Future<void> fetchProgressions(int idEleve) async {
    _isLoading = true;
    _errorMessage = null;
    notifyListeners();

    try {
      final token = TokenService.getToken()!;
      final response = await ApiService.get(
        ApiEndpoints.teacherProgressionByEleve(idEleve),
        token,
      );
      _progressions = response;
    } catch (e) {
      _errorMessage = 'Erreur lors du chargement des progressions';
    }

    _isLoading = false;
    notifyListeners();
  }

  // -----------------------------------------------
  // Recuperer la derniere progression d'un eleve
  // -----------------------------------------------
  Future<void> fetchDerniereProgression(int idEleve) async {
    _isLoading = true;
    _errorMessage = null;
    notifyListeners();

    try {
      final token = TokenService.getToken()!;
      final response = await ApiService.get(
        ApiEndpoints.teacherDerniereProgression(idEleve),
        token,
      );
      _derniereProgression = response;
    } catch (e) {
      _errorMessage = 'Erreur lors du chargement de la dernière progression';
    }

    _isLoading = false;
    notifyListeners();
  }

  // -----------------------------------------------
  // Enregistrer une progression
  // -----------------------------------------------
  Future<bool> enregistrerProgression({
    required int idEleve,
    required String date,
    required String typeProgression,
    required int idHizbDebut,
    required int thumDebut,
    required int idHizbFin,
    required int thumFin,
    String? commentaire,
  }) async {
    _isLoading = true;
    _errorMessage = null;
    notifyListeners();

    try {
      final token = TokenService.getToken()!;
      await ApiService.post(
        ApiEndpoints.teacherProgression,
        {
          'id_eleve': idEleve,
          'date_progression': date,
          'type_progression': typeProgression,
          'id_hizb_debut': idHizbDebut,
          'thum_debut': thumDebut,
          'id_hizb_fin': idHizbFin,
          'thum_fin': thumFin,
          if (commentaire != null) 'commentaire': commentaire,
        },
        token: token,
      );

      // Rafraichir les progressions
      await fetchProgressions(idEleve);

      _isLoading = false;
      notifyListeners();
      return true;
    } catch (e) {
      _errorMessage = 'Erreur lors de l\'enregistrement de la progression';
      _isLoading = false;
      notifyListeners();
      return false;
    }
  }

  // -----------------------------------------------
  // Modifier une progression
  // -----------------------------------------------
  Future<bool> modifierProgression({
    required int idProgression,
    required int idEleve,
    String? typeProgression,
    int? idHizbFin,
    int? thumFin,
    String? commentaire,
  }) async {
    _isLoading = true;
    _errorMessage = null;
    notifyListeners();

    try {
      final token = TokenService.getToken()!;
      await ApiService.put(
        ApiEndpoints.teacherProgressionById(idProgression),
        {
          if (typeProgression != null) 'type_progression': typeProgression,
          if (idHizbFin != null) 'id_hizb_fin': idHizbFin,
          if (thumFin != null) 'thum_fin': thumFin,
          if (commentaire != null) 'commentaire': commentaire,
        },
        token,
      );

      // Rafraichir les progressions
      await fetchProgressions(idEleve);

      _isLoading = false;
      notifyListeners();
      return true;
    } catch (e) {
      _errorMessage = 'Erreur lors de la modification de la progression';
      _isLoading = false;
      notifyListeners();
      return false;
    }
  }

  // -----------------------------------------------
  // Recuperer les evaluations d'un eleve
  // -----------------------------------------------
  Future<void> fetchEvaluations(int idEleve) async {
    _isLoading = true;
    _errorMessage = null;
    notifyListeners();

    try {
      final token = TokenService.getToken()!;
      final response = await ApiService.get(
        ApiEndpoints.teacherEvaluationsByEleve(idEleve),
        token,
      );
      _evaluations = response;
    } catch (e) {
      _errorMessage = 'Erreur lors du chargement des évaluations';
    }

    _isLoading = false;
    notifyListeners();
  }

  // -----------------------------------------------
  // Enregistrer une evaluation
  // -----------------------------------------------
  Future<bool> enregistrerEvaluation({
    required int idEleve,
    required String date,
    required String score,
    int? idHizbEvalue,
    int? thumDebutEvalue,
    int? thumFinEvalue,
    String? commentaire,
  }) async {
    _isLoading = true;
    _errorMessage = null;
    notifyListeners();

    try {
      final token = TokenService.getToken()!;
      await ApiService.post(
        ApiEndpoints.teacherEvaluations,
        {
          'id_eleve': idEleve,
          'date_evaluation': date,
          'score': score,
          if (idHizbEvalue != null) 'id_hizb_evalue': idHizbEvalue,
          if (thumDebutEvalue != null) 'thum_debut_evalue': thumDebutEvalue,
          if (thumFinEvalue != null) 'thum_fin_evalue': thumFinEvalue,
          if (commentaire != null) 'commentaire': commentaire,
        },
        token: token,
      );

      // Rafraichir les evaluations
      await fetchEvaluations(idEleve);

      _isLoading = false;
      notifyListeners();
      return true;
    } catch (e) {
      _errorMessage = 'Erreur lors de l\'enregistrement de l\'évaluation';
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