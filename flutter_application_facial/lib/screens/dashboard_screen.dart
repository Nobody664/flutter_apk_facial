import 'package:flutter/material.dart';
import 'login_screen.dart';

import 'reportes_screen.dart';
import 'registrar_alumno_screen.dart';
import 'registrar_usuario_screen.dart';

class DashboardScreen extends StatelessWidget {
  const DashboardScreen({super.key});

  void _logout(BuildContext context) async {
    Navigator.pushReplacement(
      context,
      MaterialPageRoute(builder: (_) => const LoginScreen()),
    );
  }

  @override
  Widget build(BuildContext context) {
    return Scaffold(
      appBar: AppBar(title: const Text("Dashboard")),
      drawer: Drawer(
        child: ListView(
          padding: EdgeInsets.zero,
          children: [
            const DrawerHeader(
              decoration: BoxDecoration(color: Colors.blue),
              child: Text("Menú", style: TextStyle(color: Colors.white, fontSize: 24)),
            ),
            ListTile(
              title: const Text("Reportes"),
              onTap: () => Navigator.push(context, MaterialPageRoute(builder: (_) => const ReportesScreen())),
            ),
            ListTile(
              title: const Text("Registrar Alumno"),
              onTap: () => Navigator.push(context, MaterialPageRoute(builder: (_) => const RegistrarAlumnoScreen())),
            ),
            ListTile(
              title: const Text("Crear Usuario"),
              onTap: () => Navigator.push(context, MaterialPageRoute(builder: (_) => const RegistrarUsuarioScreen())),
            ),
            ListTile(
              title: const Text("Cerrar Sesión"),
              onTap: () => _logout(context),
            ),
          ],
        ),
      ),
      body: const Center(child: Text("Bienvenido al sistema de reconocimiento facial")),
    );
  }
}

