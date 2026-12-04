// teacher/screens/progression_screen.dart
// Ecran de gestion de la progression journalière

import 'package:flutter/material.dart';
import 'package:provider/provider.dart';
import '../providers/presence_provider.dart';
import '../providers/progression_provider.dart';
import '../../shared/widgets/loading_widget.dart';

class ProgressionScreen extends StatefulWidget {
  const ProgressionScreen({Key? key}) : super(key: key);

  @override
  State<ProgressionScreen> createState() => _ProgressionScreenState();
}

class _ProgressionScreenState extends State<ProgressionScreen> {
  final String _today = DateTime.now().toIso8601String().substring(0, 10);

  @override
  void initState() {
    super.initState();
    // Charger les eleves presents aujourd'hui
    WidgetsBinding.instance.addPostFrameCallback((_) {
      context.read<PresenceProvider>().fetchPresentsByDate(_today);
    });
  }

  // -----------------------------------------------
  // Dialog pour enregistrer la progression
  // -----------------------------------------------
  void _showProgressionDialog(BuildContext context, dynamic eleve) {
    String typeProgression = 'nouveau';
    final hizbDebutController = TextEditingController(
        text: eleve['hizb_actuel'].toString());
    final thumDebutController = TextEditingController(
        text: eleve['thum_actuel'].toString());
    final hizbFinController = TextEditingController(
        text: eleve['hizb_actuel'].toString());
    final thumFinController = TextEditingController();
    final commentaireController = TextEditingController();

    showDialog(
      context: context,
      builder: (context) => StatefulBuilder(
        builder: (context, setStateDialog) => AlertDialog(
          title: Text('Progression - ${eleve['nom']}'),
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
                        'Hizb actuel: ${eleve['hizb_actuel']} | Thum: ${eleve['thum_actuel']}',
                        style: const TextStyle(fontSize: 13),
                      ),
                    ],
                  ),
                ),
                const SizedBox(height: 16),

                // Type de progression
                const Text('Type de progression:',
                    style: TextStyle(fontWeight: FontWeight.bold)),
                const SizedBox(height: 8),
                Row(
                  children: [
                    // Nouveau
                    Expanded(
                      child: GestureDetector(
                        onTap: () => setStateDialog(
                                () => typeProgression = 'nouveau'),
                        child: Container(
                          padding: const EdgeInsets.all(8),
                          decoration: BoxDecoration(
                            color: typeProgression == 'nouveau'
                                ? Colors.green
                                : Colors.grey.shade200,
                            borderRadius: BorderRadius.circular(8),
                          ),
                          child: Text(
                            'Nouveau',
                            textAlign: TextAlign.center,
                            style: TextStyle(
                              color: typeProgression == 'nouveau'
                                  ? Colors.white
                                  : Colors.black,
                              fontWeight: FontWeight.bold,
                            ),
                          ),
                        ),
                      ),
                    ),
                    const SizedBox(width: 8),

                    // Revision
                    Expanded(
                      child: GestureDetector(
                        onTap: () => setStateDialog(
                                () => typeProgression = 'revision'),
                        child: Container(
                          padding: const EdgeInsets.all(8),
                          decoration: BoxDecoration(
                            color: typeProgression == 'revision'
                                ? Colors.blue
                                : Colors.grey.shade200,
                            borderRadius: BorderRadius.circular(8),
                          ),
                          child: Text(
                            'Révision',
                            textAlign: TextAlign.center,
                            style: TextStyle(
                              color: typeProgression == 'revision'
                                  ? Colors.white
                                  : Colors.black,
                              fontWeight: FontWeight.bold,
                            ),
                          ),
                        ),
                      ),
                    ),
                  ],
                ),
                const SizedBox(height: 16),

                // De (hizb / thum)
                const Text('De:',
                    style: TextStyle(fontWeight: FontWeight.bold)),
                const SizedBox(height: 8),
                Row(
                  children: [
                    Expanded(
                      child: TextField(
                        controller: hizbDebutController,
                        keyboardType: TextInputType.number,
                        decoration: InputDecoration(
                          labelText: 'Hizb début',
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
                  ],
                ),
                const SizedBox(height: 12),

                // A (hizb / thum)
                const Text('À:',
                    style: TextStyle(fontWeight: FontWeight.bold)),
                const SizedBox(height: 8),
                Row(
                  children: [
                    Expanded(
                      child: TextField(
                        controller: hizbFinController,
                        keyboardType: TextInputType.number,
                        decoration: InputDecoration(
                          labelText: 'Hizb fin',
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
              style:
              ElevatedButton.styleFrom(backgroundColor: Colors.green),
              onPressed: () async {
                // Validation
                if (thumFinController.text.isEmpty) {
                  ScaffoldMessenger.of(context).showSnackBar(
                    const SnackBar(
                      content: Text('Veuillez remplir le thum fin'),
                      backgroundColor: Colors.red,
                    ),
                  );
                  return;
                }

                Navigator.pop(context);

                final success = await context
                    .read<ProgressionProvider>()
                    .enregistrerProgression(
                  idEleve: eleve['id_eleve'],
                  date: _today,
                  typeProgression: typeProgression,
                  idHizbDebut: int.parse(hizbDebutController.text),
                  thumDebut: int.parse(thumDebutController.text),
                  idHizbFin: int.parse(hizbFinController.text),
                  thumFin: int.parse(thumFinController.text),
                  commentaire: commentaireController.text.isEmpty
                      ? null
                      : commentaireController.text,
                );

                if (mounted) {
                  ScaffoldMessenger.of(context).showSnackBar(
                    SnackBar(
                      content: Text(success
                          ? 'Progression enregistrée avec succès'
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
        title: const Text('Progression du jour'),
        backgroundColor: Colors.green,
        foregroundColor: Colors.white,
      ),
      body: Consumer<PresenceProvider>(
        builder: (context, presenceProvider, child) {
          // Chargement
          if (presenceProvider.isLoading) {
            return const LoadingWidget(message: 'Chargement...');
          }

          // Aucun present
          if (presenceProvider.presents.isEmpty) {
            return const Center(
              child: Column(
                mainAxisAlignment: MainAxisAlignment.center,
                children: [
                  Icon(Icons.people_outline, size: 64, color: Colors.grey),
                  SizedBox(height: 16),
                  Text(
                    'Aucun élève présent aujourd\'hui',
                    style: TextStyle(color: Colors.grey, fontSize: 16),
                  ),
                ],
              ),
            );
          }

          return ListView.builder(
            padding: const EdgeInsets.all(8),
            itemCount: presenceProvider.presents.length,
            itemBuilder: (context, index) {
              final eleve = presenceProvider.presents[index];

              return Card(
                margin: const EdgeInsets.symmetric(
                    vertical: 4, horizontal: 8),
                child: ListTile(
                  // Avatar
                  leading: CircleAvatar(
                    backgroundColor: Colors.green,
                    child: Text(
                      eleve['nom'][0].toUpperCase(),
                      style: const TextStyle(
                          color: Colors.white,
                          fontWeight: FontWeight.bold),
                    ),
                  ),

                  // Nom et info
                  title: Text(
                    eleve['nom'],
                    style: const TextStyle(fontWeight: FontWeight.bold),
                  ),
                  subtitle: Text(
                    'Hizb: ${eleve['hizb_actuel']} | Thum: ${eleve['thum_actuel']} | Cible: ${eleve['progression_cible']}/jour',
                    style: const TextStyle(fontSize: 12),
                  ),

                  // Bouton ajouter
                  trailing: ElevatedButton(
                    style: ElevatedButton.styleFrom(
                      backgroundColor: Colors.green,
                      padding: const EdgeInsets.symmetric(horizontal: 12),
                    ),
                    onPressed: () =>
                        _showProgressionDialog(context, eleve),
                    child: const Text(
                      'Ajouter',
                      style: TextStyle(color: Colors.white, fontSize: 12),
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