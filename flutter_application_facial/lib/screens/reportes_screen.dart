import 'package:flutter/material.dart';
import '../services/api_service.dart';

class ReportesScreen extends StatefulWidget {
  const ReportesScreen({super.key});

  @override
  State<ReportesScreen> createState() => _ReportesScreenState();
}

class _ReportesScreenState extends State<ReportesScreen> {
  List<dynamic> _reportes = [];
  bool _isLoading = true;

  @override
  void initState() {
    super.initState();
    _loadReportes();
  }


  void _loadReportes() async {
    try {
      final data = await ApiService.getReportes();
      setState(() {
        _reportes = data;
        _isLoading = false;
      });

    if (!mounted) return; // 🔥 Se asegura que el widget siga en pantalla

    } catch (e) {
      setState(() => _isLoading = false);
      ScaffoldMessenger.of(context).showSnackBar(
        const SnackBar(content: Text("Error al cargar reportes")),
      );
    }
  }


  @override
  Widget build(BuildContext context) {
    if (_isLoading) {
      return const Center(child: CircularProgressIndicator());
    }
    if (_reportes.isEmpty) {
      return const Center(child: Text("No hay reportes disponibles"));
    }
    return ListView.builder(
      itemCount: _reportes.length,
      itemBuilder: (context, index) {
        final r = _reportes[index];
        return ListTile(
          leading: const Icon(Icons.person),
          title: Text("${r['nombre']} ${r['apellido']}"),
          subtitle: Text("Grado: ${r['grado']} - Sección: ${r['seccion']}"),
        );
      },
    );
  }
}
