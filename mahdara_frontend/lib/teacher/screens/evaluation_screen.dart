// teacher/screens/evaluation_screen.dart
// Ecran de gestion des évaluations hebdomadaires

import 'package:flutter/material.dart';
import 'package:provider/provider.dart';
import '../providers/presence_provider.dart';
import '../providers/progression_provider.dart';
import '../../shared/widgets/loading_widget.dart';

class EvaluationScreen extends StatefulWidget {
  const EvaluationScreen({Key? key}) : super(key: key);

  @override
  State<EvaluationScreen> createState() => _EvaluationScreenState();
}

class _EvaluationScreenState extends State<EvaluationScreen> {
  final String _today = DateTime.now().toIso8601String().substring(0, 10);

  @override
  void initState() {
    super.initState();
    WidgetsBinding.instance.addPostFrameCallback((_) {
      context.read<PresenceProvider>().fetchEleves();
    });
  }

  // -----------------------------------------------
  // Couleur selon le score
  // -----------------------------------------------
  Color _getScoreColor(String score) {
    switch (score) {
      case 'Excellent':
        return Colors.green;
      case 'Très bon':
        return Colors.lightGreen;
      case 'Bon':
        return Colors.blue;
      case 'Passable':
        return Colors.orange;
      case 'Faible':
        return Colors.red;
      default:
        return Colors.grey;
    }
  }

  // -----------------------------------------------
  // Dialog pour enregistrer une evaluation
  // -----------------------------------------------
  void _showEvaluationDialog(BuildContext context, dynamic eleve) {
    String scoreSelectionne = 'Bon';
    final hizbController = TextEditingController(
        text: eleve['hizb_actuel'].toString());
    final thumDebutController = TextEditingController();
    final thumFinController = TextEditingController(
        text: eleve['thum_actuel'].toString());
    final commentaireController = TextEditingController();

    final scores = ['Excellent', 'Très bon', 'Bon', 'Passable', 'Faible'];

    showDialog(
      context: context,
      builder: (context) => StatefulBuilder(
        builder: (context, setStateDialog) => AlertDialog(
          title: Text('Évaluation - ${eleve['nom']}'),
          content: SingleChildScrollView(
            child: Column(
              mainAxisSize: MainAxisSize.min,
              crossAxisAlignment: CrossAxisAlignment.start,
              children: [
                // Info eleve
                Container(
                  padding: const EdgeInsets.all(8),
                  decoration: BoxDecoration(
                    color: Colors.green.shade50,
                    borderRadius: BorderRadius.circular(8),
                  ),
                  child: Row(
                    children: [
                      const Icon(Icons.info, color: Colors.green, size: 16),
                      const SizedBox(width: 8),
                      Text(
                        'Niveau: ${eleve['niveau']} | Hizb: ${eleve['hizb_actuel']}',
                        style: const TextStyle(fontSize: 13),
                      ),
                    ],
                  ),
                ),
                const SizedBox(height: 16),

                // Hizb evalue
                const Text('Hizb évalué:',
                    style: TextStyle(fontWeight: FontWeight.bold)),
                const SizedBox(height: 8),
                Row(
                  children: [
                    Expanded(
                      child: TextField(
                        controller: hizbController,
                        keyboardType: TextInputType.number,
                        decoration: InputDecoration(
                          labelText: 'Hizb',
                          border: OutlineInputBorder(
                            borderRadius: BorderRadius.circular(8),
                          ),
                        ),
                      ),
                    ),
                    const SizedBox(width: 8),
                    Expanded(
                      child: TextField(
                        controller: thumDebutController,
                        keyboardType: TextInputType.number,
                        decoration: InputDecoration(
                          labelText: 'Thum début',
                          border: OutlineInputBorder(
                            borderRadius: BorderRadius.circular(8),
                          ),
                        ),
                      ),
                    ),
                    const SizedBox(width: 8),
                    Expanded(
                      child: TextField(
                        controller: thumFinController,
                        keyboardType: TextInputType.number,
                        decoration: InputDecoration(
                          labelText: 'Thum fin',
                          border: OutlineInputBorder(
                            borderRadius: BorderRadius.circular(8),
                          ),
                        ),
                      ),
                    ),
                  ],
                ),
                const SizedBox(height: 16),

                // Score
                const Text('Score:',
                    style: TextStyle(fontWeight: FontWeight.bold)),
                const SizedBox(height: 8),
                Wrap(
                  spacing: 8,
                  children: scores.map((score) {
                    return GestureDetector(
                      onTap: () => setStateDialog(
                              () => scoreSelectionne = score),
                      child: Chip(
                        label: Text(
                          score,
                          style: TextStyle(
                            color: scoreSelectionne == score
                                ? Colors.white
                                : Colors.black,
                            fontSize: 12,
                          ),
                        ),
                        backgroundColor: scoreSelectionne == score
                            ? _getScoreColor(score)
                            : Colors.grey.shade200,
                      ),
                    );
                  }).toList(),
                ),
                const SizedBox(height: 12),

                // Commentaire
                TextField(
                  controller: commentaireController,
                  maxLines: 2,
                  decoration: InputDecoration(
                    labelText: 'Commentaire (optionnel)',
                    border: OutlineInputBorder(
                      borderRadius: BorderRadius.circular(8),
                    ),
                  ),
                ),
              ],
            ),
          ),
          actions: [
            TextButton(
              onPressed: () => Navigator.pop(context),
              child: const Text('Annuler'),
            ),
            ElevatedButton(
              style: ElevatedButton.styleFrom(
                  backgroundColor: Colors.green),
              onPressed: () async {
                Navigator.pop(context);
                final success = await context
                    .read<ProgressionProvider>()
                    .enregistrerEvaluation(
                  idEleve: eleve['id_eleve'],
                  date: _today,
                  score: scoreSelectionne,
                  idHizbEvalue: hizbController.text.isNotEmpty
                      ? int.parse(hizbController.text)
                      : null,
                  thumDebutEvalue: thumDebutController.text.isNotEmpty
                      ? int.parse(thumDebutController.text)
                      : null,
                  thumFinEvalue: thumFinController.text.isNotEmpty
                      ? int.parse(thumFinController.text)
                      : null,
                  commentaire: commentaireController.text.isEmpty
                      ? null
                      : commentaireController.text,
                );

                if (mounted) {
                  ScaffoldMessenger.of(context).showSnackBar(
                    SnackBar(
                      content: Text(success
                          ? 'Évaluation enregistrée avec succès'
                          : 'Erreur lors de l\'enregistrement'),
                      backgroundColor:
                      success ? Colors.green : Colors.red,
                    ),
                  );
                }
              },
              child: const Text(
                'Enregistrer',
                style: TextStyle(color: Colors.white),
              ),
            ),
          ],
        ),
      ),
    );
  }

  @override
  Widget build(BuildContext context) {
    return Scaffold(
      appBar: AppBar(
        title: const Text('Évaluations hebdomadaires'),
        backgroundColor: Colors.green,
        foregroundColor: Colors.white,
      ),
      body: Consumer<PresenceProvider>(
        builder: (context, provider, child) {
          if (provider.isLoading) {
            return const LoadingWidget(message: 'Chargement...');
          }

          if (provider.eleves.isEmpty) {
            return const Center(child: Text('Aucun élève trouvé'));
          }

          return ListView.builder(
            padding: const EdgeInsets.all(8),
            itemCount: provider.eleves.length,
            itemBuilder: (context, index) {
              final eleve = provider.eleves[index];

              return Card(
                margin: const EdgeInsets.symmetric(
                    vertical: 4, horizontal: 8),
                child: ListTile(
                  leading: CircleAvatar(
                    backgroundColor: Colors.green,
                    child: Text(
                      eleve['nom'][0].toUpperCase(),
                      style: const TextStyle(
                          color: Colors.white,
                          fontWeight: FontWeight.bold),
                    ),
                  ),
                  title: Text(
                    eleve['nom'],
                    style: const TextStyle(fontWeight: FontWeight.bold),
                  ),
                  subtitle: Text(
                    'Niveau: ${eleve['niveau']} | Hizb: ${eleve['hizb_actuel']}',
                    style: const TextStyle(fontSize: 12),
                  ),
                  trailing: ElevatedButton(
                    style: ElevatedButton.styleFrom(
                      backgroundColor: Colors.green,
                      padding:
                      const EdgeInsets.symmetric(horizontal: 12),
                    ),
                    onPressed: () =>
                        _showEvaluationDialog(context, eleve),
                    child: const Text(
                      'Évaluer',
                      style:
                      TextStyle(color: Colors.white, fontSize: 12),
                    ),
                  ),
                ),
              );
            },
          );
        },
      ),
    );
  }
}