// main.dart
// Point d'entree de l'application

import 'package:flutter/material.dart';
import 'package:provider/provider.dart';
import 'auth/login_screen.dart';
import 'teacher/screens/teacher_home_screen.dart';
import 'teacher/providers/presence_provider.dart';
import 'teacher/providers/progression_provider.dart';

void main() {
  runApp(const MyApp());
}

class MyApp extends StatelessWidget {
  const MyApp({Key? key}) : super(key: key);

  @override
  Widget build(BuildContext context) {
    return MultiProvider(
      providers: [
        ChangeNotifierProvider(create: (_) => PresenceProvider()),
        ChangeNotifierProvider(create: (_) => ProgressionProvider()),
      ],
      child: MaterialApp(
        title: 'Mahdara App',
        debugShowCheckedModeBanner: false,
        theme: ThemeData(primaryColor: Colors.green),
        initialRoute: '/login',
        routes: {
          '/login': (context) => const LoginScreen(),
          '/admin': (context) => const Scaffold(
            body: Center(child: Text('Admin Home')),
          ),
          '/teacher': (context) => const TeacherHomeScreen(),
          '/parent': (context) => const Scaffold(
            body: Center(child: Text('Parent Home')),
          ),
        },
      ),
    );
  }


}