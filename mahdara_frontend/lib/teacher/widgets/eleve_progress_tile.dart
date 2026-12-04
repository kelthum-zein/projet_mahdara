// teacher/widgets/eleve_progress_tile.dart
// Widget reutilisable pour afficher la progression d'un eleve

import 'package:flutter/material.dart';

class EleveProgressTile extends StatelessWidget {
  final dynamic eleve;
  final dynamic derniereProgression;
  final VoidCallback? onTap;
  final Widget? trailing;

  const EleveProgressTile({
    Key? key,
    required this.eleve,
    this.derniereProgression,
    this.onTap,
    this.trailing,
  }) : super(key: key);

  // -----------------------------------------------
  // Couleur selon le niveau
  // -----------------------------------------------
  Color _getNiveauColor(String niveau) {
    switch (niveau) {
      case 'Avancé':
        return Colors.green;
      case 'Moyen':
        return Colors.orange;
      case 'Débutant':
        return Colors.red;
      default:
        return Colors.grey;
    }
  }

  // -----------------------------------------------
  // Pourcentage de progression (sur 60 hizbs)
  // -----------------------------------------------
  double _getProgressionPourcentage() {
    final hizb = eleve['hizb_actuel'] ?? 1;
    return (hizb / 60).clamp(0.0, 1.0);
  }

  @override
  Widget build(BuildContext context) {
    return Card(
      margin: const EdgeInsets.symmetric(vertical: 4, horizontal: 8),
      elevation: 2,
      shape: RoundedRectangleBorder(
        borderRadius: BorderRadius.circular(10),
      ),
      child: InkWell(
        onTap: onTap,
        borderRadius: BorderRadius.circular(10),
        child: Padding(
          padding: const EdgeInsets.all(12),
          child: Column(
            crossAxisAlignment: CrossAxisAlignment.start,
            children: [
              Row(
                children: [
                  // Avatar
                  CircleAvatar(
                    backgroundColor:
                    _getNiveauColor(eleve['niveau'] ?? 'Moyen'),
                    child: Text(
                      eleve['nom'][0].toUpperCase(),
                      style: const TextStyle(
                        color: Colors.white,
                        fontWeight: FontWeight.bold,
                      ),
                    ),
                  ),
                  const SizedBox(width: 12),

                  // Infos eleve
                  Expanded(
                    child: Column(
                      crossAxisAlignment: CrossAxisAlignment.start,
                      children: [
                        // Nom
                        Text(
                          eleve['nom'],
                          style: const TextStyle(
                            fontWeight: FontWeight.bold,
                            fontSize: 15,
                          ),
                        ),
                        const SizedBox(height: 2),

                        // Niveau et progression cible
                        Row(
                          children: [
                            Container(
                              padding: const EdgeInsets.symmetric(
                                  horizontal: 6, vertical: 2),
                              decoration: BoxDecoration(
                                color: _getNiveauColor(
                                    eleve['niveau'] ?? 'Moyen'),
                                borderRadius: BorderRadius.circular(4),
                              ),
                              child: Text(
                                eleve['niveau'] ?? 'Moyen',
                                style: const TextStyle(
                                  color: Colors.white,
                                  fontSize: 11,
                                ),
                              ),
                            ),
                            const SizedBox(width: 8),
                            Text(
                              '${eleve['progression_cible']} thum/jour',
                              style: const TextStyle(
                                  fontSize: 12, color: Colors.grey),
                            ),
                          ],
                        ),
                      ],
                    ),
                  ),

                  // Widget trailing optionnel
                  if (trailing != null) trailing!,
                ],
              ),
              const SizedBox(height: 10),

              // Barre de progression
              Row(
                children: [
                  const Icon(Icons.book, size: 14, color: Colors.grey),
                  const SizedBox(width: 4),
                  Text(
                    'Hizb ${eleve['hizb_actuel']} / 60',
                    style: const TextStyle(
                        fontSize: 12, color: Colors.grey),
                  ),
                  const Spacer(),
                  Text(
                    '${(_getProgressionPourcentage() * 100).toStringAsFixed(1)}%',
                    style: const TextStyle(
                      fontSize: 12,
                      fontWeight: FontWeight.bold,
                      color: Colors.green,
                    ),
                  ),
                ],
              ),
              const SizedBox(height: 4),
              LinearProgressIndicator(
                value: _getProgressionPourcentage(),
                backgroundColor: Colors.grey.shade200,
                valueColor:
                const AlwaysStoppedAnimation<Color>(Colors.green),
                minHeight: 6,
                borderRadius: BorderRadius.circular(3),
              ),

              // Derniere progression
              if (derniereProgression != null) ...[
                const SizedBox(height: 8),
                Container(
                  padding: const EdgeInsets.all(6),
                  decoration: BoxDecoration(
                    color: Colors.green.shade50,
                    borderRadius: BorderRadius.circular(6),
                  ),
                  child: Row(
                    children: [
                      const Icon(Icons.history,
                          size: 14, color: Colors.green),
                      const SizedBox(width: 4),
                      Text(
                        'Dernière: Hizb ${derniereProgression['id_hizb_debut']} Thum ${derniereProgression['thum_debut']} → Hizb ${derniereProgression['id_hizb_fin']} Thum ${derniereProgression['thum_fin']}',
                        style: const TextStyle(
                            fontSize: 11, color: Colors.green),
                      ),
                    ],
                  ),
                ),
              ],
            ],
          ),
        ),
      ),
    );
  }
}