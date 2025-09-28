import 'package:flutter/material.dart';

class CustomDrawer extends StatelessWidget {
  final Function(String) onSelect;

  const CustomDrawer({super.key, required this.onSelect});

  @override
  Widget build(BuildContext context) {
    return Drawer(
      child: ListView(
        padding: EdgeInsets.zero,
        children: [
          const DrawerHeader(
            decoration: BoxDecoration(color: Colors.indigo),
            child: Text("Menú", style: TextStyle(color: Colors.white, fontSize: 20)),
          ),
          ListTile(
            leading: const Icon(Icons.home),
            title: const Text("Dashboard"),
            onTap: () => onSelect("home"),
          ),
          ListTile(
            leading: const Icon(Icons.bar_chart),
            title: const Text("Reportes"),
            onTap: () => onSelect("reportes"),
          ),
          ListTile(
            leading: const Icon(Icons.school),
            title: const Text("Registrar Alumno"),
            onTap: () => onSelect("registrar_alumno"),
          ),
          ListTile(
            leading: const Icon(Icons.person_add),
            title: const Text("Crear Usuario"),
            onTap: () => onSelect("registrar_usuario"),
          ),
          ListTile(
            leading: const Icon(Icons.logout),
            title: const Text("Cerrar Sesión"),
            onTap: () => onSelect("logout"),
          ),
        ],
      ),
    );
  }
}
