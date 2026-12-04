// auth/login_screen.dart
// Ecran de connexion pour tous les utilisateurs

import 'package:flutter/material.dart';
import '../core/auth_service.dart';
import '../core/token_service.dart';
import '../shared/widgets/custom_button.dart';
import '../shared/widgets/custom_textfield.dart';

class LoginScreen extends StatefulWidget {
  const LoginScreen({Key? key}) : super(key: key);

  @override
  State<LoginScreen> createState() => _LoginScreenState();
}

class _LoginScreenState extends State<LoginScreen> {
  final emailController = TextEditingController();
  final passwordController = TextEditingController();
  bool isLoading = false;
  String? errorMessage;

  // -----------------------------------------------
  // Fonction de connexion
  // -----------------------------------------------
  void login() async {
    // Validation des champs
    if (emailController.text.isEmpty || passwordController.text.isEmpty) {
      setState(() => errorMessage = 'Veuillez remplir tous les champs');
      return;
    }

    setState(() {
      isLoading = true;
      errorMessage = null;
    });

    try {
      final response = await AuthService.login(
        emailController.text.trim(),
        passwordController.text.trim(),
      );

      // Verification de la reponse
      if (response['token'] == null) {
        setState(() {
          errorMessage = response['detail'] ?? 'Identifiants incorrects';
          isLoading = false;
        });
        return;
      }

      // Sauvegarde de la session
      TokenService.saveSession(
        token: response['token'],
        role: response['role'],
        nom: response['nom'],
        id: response['id'] ?? 0,
      );

      setState(() => isLoading = false);

      // Navigation selon le role
      if (response['role'] == 'admin') {
        Navigator.pushReplacementNamed(context, '/admin');
      } else if (response['role'] == 'enseignant' ||
          response['role'] == 'assistant') {
        Navigator.pushReplacementNamed(context, '/teacher');
      } else if (response['role'] == 'parent') {
        Navigator.pushReplacementNamed(context, '/parent');
      } else {
        setState(() => errorMessage = 'Rôle non reconnu');
      }
    } catch (e) {
      setState(() {
        errorMessage = 'Erreur de connexion. Vérifiez votre réseau.';
        isLoading = false;
      });
    }
  }

  @override
  void dispose() {
    emailController.dispose();
    passwordController.dispose();
    super.dispose();
  }

  @override
  Widget build(BuildContext context) {
    return Scaffold(
      backgroundColor: Colors.white,
      body: Padding(
        padding: const EdgeInsets.all(24.0),
        child: Column(
          mainAxisAlignment: MainAxisAlignment.center,
          children: [
            // Logo
            const Icon(Icons.mosque, size: 80, color: Colors.green),
            const SizedBox(height: 10),
            const Text(
              'Mahdara App',
              style: TextStyle(
                fontSize: 24,
                fontWeight: FontWeight.bold,
                color: Colors.green,
              ),
            ),
            const SizedBox(height: 40),

            // Champ Email
            CustomTextField(
              label: 'Email',
              controller: emailController,
            ),
            const SizedBox(height: 16),

            // Champ Mot de passe
            CustomTextField(
              label: 'Mot de passe',
              controller: passwordController,
              isPassword: true,
            ),
            const SizedBox(height: 16),

            // Message d'erreur
            if (errorMessage != null)
              Container(
                padding: const EdgeInsets.all(10),
                decoration: BoxDecoration(
                  color: Colors.red.shade50,
                  borderRadius: BorderRadius.circular(8),
                  border: Border.all(color: Colors.red.shade200),
                ),
                child: Row(
                  children: [
                    const Icon(Icons.error_outline, color: Colors.red),
                    const SizedBox(width: 8),
                    Expanded(
                      child: Text(
                        errorMessage!,
                        style: const TextStyle(color: Colors.red),
                      ),
                    ),
                  ],
                ),
              ),
            const SizedBox(height: 24),

            // Bouton connexion
            CustomButton(
              text: 'Se connecter',
              onPressed: login,
              isLoading: isLoading,
            ),
          ],
        ),
      ),
    );
  }
}