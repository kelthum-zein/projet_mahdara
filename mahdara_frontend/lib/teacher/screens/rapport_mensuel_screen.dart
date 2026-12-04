// teacher/screens/rapport_mensuel_screen.dart
// Ecran de consultation des rapports mensuels

import 'package:flutter/material.dart';
import 'package:provider/provider.dart';
import 'package:http/http.dart' as http;
import 'dart:convert';
import '../providers/presence_provider.dart';
import '../providers/progression_provider.dart';
import '../../shared/widgets/loading_widget.dart';
import '../../core/token_service.dart';

class RapportMensuelScreen extends StatefulWidget {
  const RapportMensuelScreen({Key? key}) : super(key: key);

  @override
  State<RapportMensuelScreen> createState() => _RapportMensuelScreenState();
}

class _RapportMensuelScreenState extends State<RapportMensuelScreen> {
  int _moisSelectionne = DateTime.now().month;
  int _anneeSelectionnee = DateTime.now().year;
  dynamic _eleveSelectionne;
  dynamic _rapport;
  bool _isLoading = false;

  final List<String> _mois = [
    'Janvier', 'Février', 'Mars', 'Avril',
    'Mai', 'Juin', 'Juillet', 'Août',
    'Septembre', 'Octobre', 'Novembre', 'Décembre'
  ];

  @override
  void initState() {
    super.initState();
    WidgetsBinding.instance.addPostFrameCallback((_) {
      context.read<PresenceProvider>().fetchEleves();
    });
  }

  // -----------------------------------------------
  // Charger le rapport mensuel
  // -----------------------------------------------
  Future<void> _chargerRapport() async {
    if (_eleveSelectionne == null) return;

    setState(() {
      _isLoading = true;
      _rapport = null;
    });

    try {
      final token = TokenService.getToken();
      if (token == null) {
        setState(() => _isLoading = false);
        _showError('Token non trouvé. Veuillez vous reconnecter.');
        return;
      }

      final response = await http.get(
        Uri.parse(
            'http://localhost:8000/teacher/rapports/${_eleveSelectionne['id_eleve']}/$_moisSelectionne/$_anneeSelectionnee'),
        headers: {
          'Content-Type': 'application/json',
          'Authorization': 'Bearer $token',
        },
      );

      if (response.statusCode == 200) {
        setState(() {
          _rapport = json.decode(response.body);
          _isLoading = false;
        });
      } else if (response.statusCode == 404) {
        setState(() => _isLoading = false);
        _showGenererRapportDialog();
      } else {
        setState(() => _isLoading = false);
        _showError('Erreur: ${response.statusCode}');
      }
    } catch (e) {
      setState(() => _isLoading = false);
      _showError('Erreur: $e');
    }
  }

  // -----------------------------------------------
  // Générer le rapport automatiquement
  // -----------------------------------------------
  Future<void> _genererRapport() async {
    if (_eleveSelectionne == null) return;

    setState(() => _isLoading = true);

    try {
      final token = TokenService.getToken();
      if (token == null) {
        setState(() => _isLoading = false);
        return;
      }

      final response = await http.post(
        Uri.parse(
            'http://localhost:8000/teacher/rapports/${_eleveSelectionne['id_eleve']}/$_moisSelectionne/$_anneeSelectionnee/generer'),
        headers: {
          'Content-Type': 'application/json',
          'Authorization': 'Bearer $token',
        },
      );

      if (response.statusCode == 200) {
        setState(() => _isLoading = false);
        ScaffoldMessenger.of(context).showSnackBar(
          const SnackBar(
            content: Text('Rapport généré avec succès'),
            backgroundColor: Colors.green,
          ),
        );
        _chargerRapport();
      } else {
        setState(() => _isLoading = false);
        final error = json.decode(response.body);
        _showError(error['detail'] ?? 'Erreur');
      }
    } catch (e) {
      setState(() => _isLoading = false);
      _showError('Erreur: $e');
    }
  }

  // -----------------------------------------------
  // Dialog pour générer le rapport
  // -----------------------------------------------
  void _showGenererRapportDialog() {
    showDialog(
      context: context,
      builder: (context) => AlertDialog(
        title: const Text('Rapport non trouvé'),
        content: const Text(
            'Aucun rapport n\'existe pour ce mois. Voulez-vous le générer automatiquement ?'),
        actions: [
          TextButton(
            onPressed: () => Navigator.pop(context),
            child: const Text('Annuler'),
          ),
          ElevatedButton(
            style: ElevatedButton.styleFrom(backgroundColor: Colors.green),
            onPressed: () {
              Navigator.pop(context);
              _genererRapport();
            },
            child: const Text(
              'Générer',
              style: TextStyle(color: Colors.white),
            ),
          ),
        ],
      ),
    );
  }

  // -----------------------------------------------
  // Afficher erreur
  // -----------------------------------------------
  void _showError(String message) {
    ScaffoldMessenger.of(context).showSnackBar(
      SnackBar(
        content: Text(message),
        backgroundColor: Colors.red,
      ),
    );
  }

  // -----------------------------------------------
  // Widget pour afficher une ligne du rapport
  // -----------------------------------------------
  Widget _buildRapportRow(String label, String value, Color color) {
    return Row(
      mainAxisAlignment: MainAxisAlignment.spaceBetween,
      children: [
        Text(
          label,
          style: const TextStyle(fontSize: 14, color: Colors.grey),
        ),
        Text(
          value,
          style: TextStyle(
            fontSize: 16,
            fontWeight: FontWeight.bold,
            color: color,
          ),
        ),
      ],
    );
  }

  // -----------------------------------------------
  // Couleur selon le taux de presence
  // -----------------------------------------------
  Color _getTauxColor(double taux) {
    if (taux >= 80) return Colors.green;
    if (taux >= 60) return Colors.orange;
    return Colors.red;
  }

  @override
  Widget build(BuildContext context) {
    return Scaffold(
      appBar: AppBar(
        title: const Text('Rapports mensuels'),
        backgroundColor: Colors.green,
        foregroundColor: Colors.white,
      ),
      body: Consumer<PresenceProvider>(
        builder: (context, presenceProvider, child) {
          if (presenceProvider.isLoading) {
            return const LoadingWidget(message: 'Chargement...');
          }

          return SingleChildScrollView(
            padding: const EdgeInsets.all(16),
            child: Column(
              crossAxisAlignment: CrossAxisAlignment.start,
              children: [
                // Selection eleve
                const Text('Élève:',
                    style: TextStyle(fontWeight: FontWeight.bold)),
                const SizedBox(height: 8),
                DropdownButtonFormField<dynamic>(
                  value: _eleveSelectionne,
                  decoration: InputDecoration(
                    border: OutlineInputBorder(
                      borderRadius: BorderRadius.circular(8),
                    ),
                    hintText: 'Choisir un élève',
                  ),
                  items: presenceProvider.eleves.map((eleve) {
                    return DropdownMenuItem(
                      value: eleve,
                      child: Text(eleve['nom']),
                    );
                  }).toList(),
                  onChanged: (value) {
                    setState(() => _eleveSelectionne = value);
                  },
                ),
                const SizedBox(height: 16),

                // Selection mois et annee
                Row(
                  children: [
                    // Mois
                    Expanded(
                      child: Column(
                        crossAxisAlignment: CrossAxisAlignment.start,
                        children: [
                          const Text('Mois:',
                              style:
                              TextStyle(fontWeight: FontWeight.bold)),
                          const SizedBox(height: 8),
                          DropdownButtonFormField<int>(
                            value: _moisSelectionne,
                            decoration: InputDecoration(
                              border: OutlineInputBorder(
                                borderRadius: BorderRadius.circular(8),
                              ),
                            ),
                            items: List.generate(12, (index) {
                              return DropdownMenuItem(
                                value: index + 1,
                                child: Text(_mois[index]),
                              );
                            }),
                            onChanged: (value) {
                              setState(
                                      () => _moisSelectionne = value!);
                            },
                          ),
                        ],
                      ),
                    ),
                    const SizedBox(width: 16),

                    // Annee
                    Expanded(
                      child: Column(
                        crossAxisAlignment: CrossAxisAlignment.start,
                        children: [
                          const Text('Année:',
                              style:
                              TextStyle(fontWeight: FontWeight.bold)),
                          const SizedBox(height: 8),
                          DropdownButtonFormField<int>(
                            value: _anneeSelectionnee,
                            decoration: InputDecoration(
                              border: OutlineInputBorder(
                                borderRadius: BorderRadius.circular(8),
                              ),
                            ),
                            items: [2024, 2025, 2026].map((annee) {
                              return DropdownMenuItem(
                                value: annee,
                                child: Text(annee.toString()),
                              );
                            }).toList(),
                            onChanged: (value) {
                              setState(
                                      () => _anneeSelectionnee = value!);
                            },
                          ),
                        ],
                      ),
                    ),
                  ],
                ),
                const SizedBox(height: 16),

                // Bouton charger
                SizedBox(
                  width: double.infinity,
                  child: ElevatedButton(
                    style: ElevatedButton.styleFrom(
                      backgroundColor: Colors.green,
                      padding: const EdgeInsets.all(14),
                      shape: RoundedRectangleBorder(
                        borderRadius: BorderRadius.circular(8),
                      ),
                    ),
                    onPressed: _eleveSelectionne == null
                        ? null
                        : _chargerRapport,
                    child: const Text(
                      'Voir le rapport',
                      style: TextStyle(
                          color: Colors.white,
                          fontWeight: FontWeight.bold),
                    ),
                  ),
                ),
                const SizedBox(height: 24),

                // Affichage rapport
                if (_isLoading)
                  const LoadingWidget(message: 'Chargement du rapport...'),

                // Rapport trouvé
                if (!_isLoading && _rapport != null) ...[
                  Card(
                    elevation: 2,
                    child: Padding(
                      padding: const EdgeInsets.all(16),
                      child: Column(
                        crossAxisAlignment: CrossAxisAlignment.start,
                        children: [
                          Text(
                            'Rapport de ${_mois[_moisSelectionne - 1]} $_anneeSelectionnee',
                            style: const TextStyle(
                              fontSize: 18,
                              fontWeight: FontWeight.bold,
                            ),
                          ),
                          const Divider(height: 24),
                          
                          // Taux de présence
                          _buildRapportRow(
                            'Taux de présence',
                            '${_rapport['taux_presence']?.toStringAsFixed(1) ?? '0'}%',
                            _getTauxColor(_rapport['taux_presence'] ?? 0),
                          ),
                          const SizedBox(height: 12),
                          
                          // Progression
                          _buildRapportRow(
                            'Début du mois',
                            'Hizb ${_rapport['hizb_debut_mois']} - Thum ${_rapport['thum_debut_mois']}',
                            Colors.blue,
                          ),
                          const SizedBox(height: 8),
                          _buildRapportRow(
                            'Fin du mois',
                            'Hizb ${_rapport['hizb_fin_mois']} - Thum ${_rapport['thum_fin_mois']}',
                            Colors.green,
                          ),
                          const SizedBox(height: 12),
                          
                          // Nombre de thums mémorisés
                          _buildRapportRow(
                            'Thums mémorisés',
                            '${_rapport['nombre_thums_memorises']?.toStringAsFixed(1) ?? '0'}',
                            Colors.orange,
                          ),
                          const SizedBox(height: 12),
                          
                          // Évaluations
                          if (_rapport['evaluations'] != null) ...[
                            const Text(
                              'Évaluations:',
                              style: TextStyle(fontWeight: FontWeight.bold),
                            ),
                            const SizedBox(height: 4),
                            Text(_rapport['evaluations']),
                            const SizedBox(height: 12),
                          ],
                          
                          // Commentaire
                          if (_rapport['commentaire'] != null) ...[
                            const Text(
                              'Commentaire:',
                              style: TextStyle(fontWeight: FontWeight.bold),
                            ),
                            const SizedBox(height: 4),
                            Text(_rapport['commentaire']),
                          ],
                        ],
                      ),
                    ),
                  ),
                ],
              ],
            ),
          );
        },
      ),
    );
  }
}