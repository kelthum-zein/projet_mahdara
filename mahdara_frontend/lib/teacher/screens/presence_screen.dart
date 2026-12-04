// teacher/screens/presence_screen.dart
// Ecran de gestion de la présence journalière

import 'package:flutter/material.dart';
import 'package:provider/provider.dart';
import '../providers/presence_provider.dart';
import '../../shared/widgets/loading_widget.dart';

class PresenceScreen extends StatefulWidget {
  const PresenceScreen({Key? key}) : super(key: key);

  @override
  State<PresenceScreen> createState() => _PresenceScreenState();
}

class _PresenceScreenState extends State<PresenceScreen> {
  final String _today = DateTime.now().toIso8601String().substring(0, 10);

  @override
  void initState() {
    super.initState();
    // Charger les eleves au demarrage
    WidgetsBinding.instance.addPostFrameCallback((_) {
      context.read<PresenceProvider>().fetchEleves();
      context.read<PresenceProvider>().fetchPresencesByDate(_today);
    });
  }

  // -----------------------------------------------
  // Verifier si un eleve a deja une presence aujourd'hui
  // -----------------------------------------------
  bool _aDejaPresence(List<dynamic> presences, int idEleve) {
    return presences.any((p) => p['id_eleve'] == idEleve);
  }

  String? _getEtat(List<dynamic> presences, int idEleve) {
    try {
      final presence = presences.firstWhere((p) => p['id_eleve'] == idEleve);
      return presence['etat'];
    } catch (e) {
      return null;
    }
  }

  int? _getIdPresence(List<dynamic> presences, int idEleve) {
    try {
      final presence = presences.firstWhere((p) => p['id_eleve'] == idEleve);
      return presence['id_presence'];
    } catch (e) {
      return null;
    }
  }

  // -----------------------------------------------
  // Dialog pour enregistrer ou modifier la presence
  // -----------------------------------------------
  void _showPresenceDialog(
      BuildContext context,
      dynamic eleve,
      bool dejaPresence,
      String? etatActuel,
      int? idPresence,
      ) {
    String etatSelectionne = etatActuel ?? 'present';
    final justificationController = TextEditingController();

    showDialog(
      context: context,
      builder: (context) => StatefulBuilder(
        builder: (context, setStateDialog) => AlertDialog(
          title: Text(eleve['nom']),
          content: Column(
            mainAxisSize: MainAxisSize.min,
            children: [
              // Niveau et progression
              Row(
                children: [
                  const Icon(Icons.school, color: Colors.green, size: 16),
                  const SizedBox(width: 4),
                  Text('Niveau: ${eleve['niveau']}'),
                  const SizedBox(width: 16),
                  const Icon(Icons.book, color: Colors.green, size: 16),
                  const SizedBox(width: 4),
                  Text('Hizb: ${eleve['hizb_actuel']}'),
                ],
              ),
              const SizedBox(height: 16),

              // Choix present / absent
              Row(
                mainAxisAlignment: MainAxisAlignment.center,
                children: [
                  // Bouton present
                  GestureDetector(
                    onTap: () => setStateDialog(
                            () => etatSelectionne = 'present'),
                    child: Container(
                      padding: const EdgeInsets.symmetric(
                          horizontal: 24, vertical: 10),
                      decoration: BoxDecoration(
                        color: etatSelectionne == 'present'
                            ? Colors.green
                            : Colors.grey.shade200,
                        borderRadius: BorderRadius.circular(8),
                      ),
                      child: Text(
                        'Présent',
                        style: TextStyle(
                          color: etatSelectionne == 'present'
                              ? Colors.white
                              : Colors.black,
                          fontWeight: FontWeight.bold,
                        ),
                      ),
                    ),
                  ),
                  const SizedBox(width: 16),

                  // Bouton absent
                  GestureDetector(
                    onTap: () => setStateDialog(
                            () => etatSelectionne = 'absent'),
                    child: Container(
                      padding: const EdgeInsets.symmetric(
                          horizontal: 24, vertical: 10),
                      decoration: BoxDecoration(
                        color: etatSelectionne == 'absent'
                            ? Colors.red
                            : Colors.grey.shade200,
                        borderRadius: BorderRadius.circular(8),
                      ),
                      child: Text(
                        'Absent',
                        style: TextStyle(
                          color: etatSelectionne == 'absent'
                              ? Colors.white
                              : Colors.black,
                          fontWeight: FontWeight.bold,
                        ),
                      ),
                    ),
                  ),
                ],
              ),

              // Justification si absent
              if (etatSelectionne == 'absent') ...[
                const SizedBox(height: 12),
                TextField(
                  controller: justificationController,
                  decoration: InputDecoration(
                    labelText: 'Justification (optionnel)',
                    border: OutlineInputBorder(
                      borderRadius: BorderRadius.circular(8),
                    ),
                  ),
                ),
              ],
            ],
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
                final provider = context.read<PresenceProvider>();

                bool success;
                if (dejaPresence && idPresence != null) {
                  // Modifier presence existante
                  success = await provider.modifierPresence(
                    idPresence: idPresence,
                    etat: etatSelectionne,
                    justification: justificationController.text.isEmpty
                        ? null
                        : justificationController.text,
                    date: _today,
                  );
                } else {
                  // Enregistrer nouvelle presence
                  success = await provider.enregistrerPresence(
                    idEleve: eleve['id_eleve'],
                    date: _today,
                    etat: etatSelectionne,
                  );
                }

                if (mounted) {
                  ScaffoldMessenger.of(context).showSnackBar(
                    SnackBar(
                      content: Text(success
                          ? 'Présence enregistrée avec succès'
                          : 'Erreur lors de l\'enregistrement'),
                      backgroundColor:
                      success ? Colors.green : Colors.red,
                    ),
                  );
                }
              },
              child: const Text(
                'Valider',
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
        title: const Text('Présence du jour'),
        backgroundColor: Colors.green,
        foregroundColor: Colors.white,
        actions: [
          // Date du jour
          Padding(
            padding: const EdgeInsets.all(8.0),
            child: Center(
              child: Text(
                _today,
                style: const TextStyle(fontSize: 13),
              ),
            ),
          ),
        ],
      ),
      body: Consumer<PresenceProvider>(
        builder: (context, provider, child) {
          // Chargement
          if (provider.isLoading) {
            return const LoadingWidget(message: 'Chargement...');
          }

          // Erreur
          if (provider.errorMessage != null) {
            return Center(
              child: Column(
                mainAxisAlignment: MainAxisAlignment.center,
                children: [
                  const Icon(Icons.error, color: Colors.red, size: 48),
                  const SizedBox(height: 8),
                  Text(provider.errorMessage!),
                  const SizedBox(height: 16),
                  ElevatedButton(
                    onPressed: () {
                      provider.fetchEleves();
                      provider.fetchPresencesByDate(_today);
                    },
                    child: const Text('Réessayer'),
                  ),
                ],
              ),
            );
          }

          // Liste vide
          if (provider.eleves.isEmpty) {
            return const Center(
              child: Text('Aucun élève trouvé'),
            );
          }

          return Column(
            children: [
              // Statistiques du jour
              Container(
                padding: const EdgeInsets.all(16),
                color: Colors.green.shade50,
                child: Row(
                  mainAxisAlignment: MainAxisAlignment.spaceAround,
                  children: [
                    _StatItem(
                      label: 'Total',
                      value: provider.eleves.length.toString(),
                      color: Colors.blue,
                    ),
                    _StatItem(
                      label: 'Présents',
                      value: provider.presences
                          .where((p) => p['etat'] == 'present')
                          .length
                          .toString(),
                      color: Colors.green,
                    ),
                    _StatItem(
                      label: 'Absents',
                      value: provider.presences
                          .where((p) => p['etat'] == 'absent')
                          .length
                          .toString(),
                      color: Colors.red,
                    ),
                    _StatItem(
                      label: 'Non marqués',
                      value: (provider.eleves.length -
                          provider.presences.length)
                          .toString(),
                      color: Colors.orange,
                    ),
                  ],
                ),
              ),

              // Liste des eleves
              Expanded(
                child: ListView.builder(
                  padding: const EdgeInsets.all(8),
                  itemCount: provider.eleves.length,
                  itemBuilder: (context, index) {
                    final eleve = provider.eleves[index];
                    final dejaPresence = _aDejaPresence(
                        provider.presences, eleve['id_eleve']);
                    final etat = _getEtat(
                        provider.presences, eleve['id_eleve']);
                    final idPresence = _getIdPresence(
                        provider.presences, eleve['id_eleve']);

                    return Card(
                      margin: const EdgeInsets.symmetric(
                          vertical: 4, horizontal: 8),
                      child: ListTile(
                        // Avatar
                        leading: CircleAvatar(
                          backgroundColor: dejaPresence
                              ? (etat == 'present'
                              ? Colors.green
                              : Colors.red)
                              : Colors.grey.shade300,
                          child: Icon(
                            dejaPresence
                                ? (etat == 'present'
                                ? Icons.check
                                : Icons.close)
                                : Icons.person,
                            color: Colors.white,
                          ),
                        ),

                        // Nom et niveau
                        title: Text(
                          eleve['nom'],
                          style: const TextStyle(
                              fontWeight: FontWeight.bold),
                        ),
                        subtitle: Text(
                          'Niveau: ${eleve['niveau']} | Hizb: ${eleve['hizb_actuel']}',
                          style: const TextStyle(fontSize: 12),
                        ),

                        // Statut
                        trailing: dejaPresence
                            ? Chip(
                          label: Text(
                            etat == 'present' ? 'Présent' : 'Absent',
                            style: const TextStyle(
                                color: Colors.white,
                                fontSize: 12),
                          ),
                          backgroundColor: etat == 'present'
                              ? Colors.green
                              : Colors.red,
                        )
                            : const Chip(
                          label: Text(
                            'Non marqué',
                            style: TextStyle(fontSize: 12),
                          ),
                          backgroundColor: Colors.orange,
                        ),

                        // Ouvrir dialog
                        onTap: () => _showPresenceDialog(
                          context,
                          eleve,
                          dejaPresence,
                          etat,
                          idPresence,
                        ),
                      ),
                    );
                  },
                ),
              ),
            ],
          );
        },
      ),
    );
  }
}

// -----------------------------------------------
// Widget statistique
// -----------------------------------------------
class _StatItem extends StatelessWidget {
  final String label;
  final String value;
  final Color color;

  const _StatItem({
    required this.label,
    required this.value,
    required this.color,
  });

  @override
  Widget build(BuildContext context) {
    return Column(
      children: [
        Text(
          value,
          style: TextStyle(
            fontSize: 24,
            fontWeight: FontWeight.bold,
            color: color,
          ),
        ),
        Text(
          label,
          style: const TextStyle(fontSize: 12, color: Colors.grey),
        ),
      ],
    );
  }
}