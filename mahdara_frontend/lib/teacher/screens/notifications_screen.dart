// teacher/screens/notifications_screen.dart
// Ecran de gestion des notifications pour l'enseignant

import 'package:flutter/material.dart';
import '../../core/api_service.dart';
import '../../core/token_service.dart';
import '../../core/constants/api_endpoints.dart';
import '../../shared/widgets/loading_widget.dart';

class NotificationsScreen extends StatefulWidget {
  const NotificationsScreen({Key? key}) : super(key: key);

  @override
  State<NotificationsScreen> createState() => _NotificationsScreenState();
}

class _NotificationsScreenState extends State<NotificationsScreen> {
  List<dynamic> _notifications = [];
  bool _isLoading = false;
  String? _errorMessage;

  @override
  void initState() {
    super.initState();
    _fetchNotifications();
  }

  // -----------------------------------------------
  // Charger les notifications
  // -----------------------------------------------
  Future<void> _fetchNotifications() async {
    setState(() {
      _isLoading = true;
      _errorMessage = null;
    });

    try {
      final token = TokenService.getToken()!;
      final response = await ApiService.get(
        ApiEndpoints.teacherNotifications,
        token,
      );
      setState(() => _notifications = response);
    } catch (e) {
      setState(() => _errorMessage = 'Erreur lors du chargement des notifications');
    }

    setState(() => _isLoading = false);
  }

  // -----------------------------------------------
  // Marquer une notification comme lue
  // -----------------------------------------------
  Future<void> _marquerLue(int idNotification) async {
    try {
      final token = TokenService.getToken()!;
      await ApiService.put(
        ApiEndpoints.teacherNotificationLue(idNotification),
        {},
        token,
      );
      await _fetchNotifications();
    } catch (e) {
      // Erreur silencieuse
    }
  }

  // -----------------------------------------------
  // Marquer toutes les notifications comme lues
  // -----------------------------------------------
  Future<void> _marquerToutesLues() async {
    try {
      final token = TokenService.getToken()!;
      await ApiService.put(
        ApiEndpoints.teacherToutesNotificationsLues,
        {},
        token,
      );
      await _fetchNotifications();
    } catch (e) {
      ScaffoldMessenger.of(context).showSnackBar(
        const SnackBar(
          content: Text('Erreur lors de la mise à jour'),
          backgroundColor: Colors.red,
        ),
      );
    }
  }

  // -----------------------------------------------
  // Couleur selon le type
  // -----------------------------------------------
  Color _getTypeColor(String type) {
    switch (type) {
      case 'Systeme':
        return Colors.blue;
      case 'Parent':
        return Colors.green;
      case 'Enseignant':
        return Colors.orange;
      default:
        return Colors.grey;
    }
  }

  IconData _getTypeIcon(String type) {
    switch (type) {
      case 'Systeme':
        return Icons.settings;
      case 'Parent':
        return Icons.family_restroom;
      case 'Enseignant':
        return Icons.school;
      default:
        return Icons.notifications;
    }
  }

  @override
  Widget build(BuildContext context) {
    final nonLues = _notifications.where((n) => n['lu'] == 0).length;

    return Scaffold(
      appBar: AppBar(
        title: Row(
          children: [
            const Text('Notifications'),
            if (nonLues > 0) ...[
              const SizedBox(width: 8),
              CircleAvatar(
                radius: 10,
                backgroundColor: Colors.red,
                child: Text(
                  nonLues.toString(),
                  style: const TextStyle(
                    color: Colors.white,
                    fontSize: 11,
                  ),
                ),
              ),
            ],
          ],
        ),
        backgroundColor: Colors.green,
        foregroundColor: Colors.white,
        actions: [
          // Marquer toutes comme lues
          if (nonLues > 0)
            TextButton(
              onPressed: _marquerToutesLues,
              child: const Text(
                'Tout lire',
                style: TextStyle(color: Colors.white),
              ),
            ),
          // Rafraichir
          IconButton(
            icon: const Icon(Icons.refresh),
            onPressed: _fetchNotifications,
          ),
        ],
      ),
      body: _isLoading
          ? const LoadingWidget(message: 'Chargement...')
          : _errorMessage != null
          ? Center(
        child: Column(
          mainAxisAlignment: MainAxisAlignment.center,
          children: [
            const Icon(Icons.error, color: Colors.red, size: 48),
            const SizedBox(height: 8),
            Text(_errorMessage!),
            const SizedBox(height: 16),
            ElevatedButton(
              onPressed: _fetchNotifications,
              child: const Text('Réessayer'),
            ),
          ],
        ),
      )
          : _notifications.isEmpty
          ? const Center(
        child: Column(
          mainAxisAlignment: MainAxisAlignment.center,
          children: [
            Icon(Icons.notifications_none,
                size: 64, color: Colors.grey),
            SizedBox(height: 16),
            Text(
              'Aucune notification',
              style: TextStyle(
                  color: Colors.grey, fontSize: 16),
            ),
          ],
        ),
      )
          : ListView.builder(
        padding: const EdgeInsets.all(8),
        itemCount: _notifications.length,
        itemBuilder: (context, index) {
          final notif = _notifications[index];
          final estLue = notif['lu'] == 1;

          return Card(
            margin: const EdgeInsets.symmetric(
                vertical: 4, horizontal: 8),
            color: estLue
                ? Colors.white
                : Colors.green.shade50,
            child: ListTile(
              // Icone type
              leading: CircleAvatar(
                backgroundColor: _getTypeColor(
                    notif['type'] ?? 'Systeme'),
                child: Icon(
                  _getTypeIcon(notif['type'] ?? 'Systeme'),
                  color: Colors.white,
                  size: 18,
                ),
              ),

              // Titre et message
              title: Text(
                notif['titre'],
                style: TextStyle(
                  fontWeight: estLue
                      ? FontWeight.normal
                      : FontWeight.bold,
                ),
              ),
              subtitle: Column(
                crossAxisAlignment: CrossAxisAlignment.start,
                children: [
                  Text(
                    notif['message'],
                    style: const TextStyle(fontSize: 13),
                  ),
                  const SizedBox(height: 4),
                  Text(
                    notif['date_creation'] ?? '',
                    style: const TextStyle(
                        fontSize: 11, color: Colors.grey),
                  ),
                ],
              ),

              // Indicateur non lue
              trailing: !estLue
                  ? IconButton(
                icon: const Icon(
                  Icons.circle,
                  color: Colors.green,
                  size: 12,
                ),
                onPressed: () => _marquerLue(
                    notif['id_notification']),
              )
                  : null,

              onTap: () {
                if (!estLue) {
                  _marquerLue(notif['id_notification']);
                }
              },
            ),
          );
        },
      ),
    );
  }
}