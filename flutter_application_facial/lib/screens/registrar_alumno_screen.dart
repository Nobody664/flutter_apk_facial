import 'package:flutter/material.dart';
import '../services/api_service.dart';

class RegistrarAlumnoScreen extends StatefulWidget {
  const RegistrarAlumnoScreen({super.key});

  @override
  State<RegistrarAlumnoScreen> createState() => _RegistrarAlumnoScreenState();
}

class _RegistrarAlumnoScreenState extends State<RegistrarAlumnoScreen> {
  final _formKey = GlobalKey<FormState>();
  final _nombreController = TextEditingController();
  final _apellidoController = TextEditingController();
  final _gradoController = TextEditingController();
  final _seccionController = TextEditingController();
  String? _sexo;

  bool _isLoading = false;

  void _submit() async {
    if (!_formKey.currentState!.validate() || _sexo == null) return;

    setState(() => _isLoading = true);

    try {
      // ⚠️ por ahora pasamos rostro vacío, luego lo conectamos con cámara/galería
      final response = await ApiService.registerAlumno(
        _nombreController.text,
        _apellidoController.text,
        _gradoController.text,
        _seccionController.text,
        _sexo!,
        "", 
      );

      if (!mounted) return; // 🔥 Se asegura que el widget siga en pantalla

      ScaffoldMessenger.of(context).showSnackBar(
        SnackBar(content: Text("Alumno registrado: ${response['nombre']}")),
      );

      _nombreController.clear();
      _apellidoController.clear();
      _gradoController.clear();
      _seccionController.clear();
      setState(() => _sexo = null);
    } catch (e) {
      ScaffoldMessenger.of(context).showSnackBar(
        const SnackBar(content: Text("Error al registrar alumno")),
      );
    } finally {
      setState(() => _isLoading = false);
    }
  }

  @override
  Widget build(BuildContext context) {
    return Padding(
      padding: const EdgeInsets.all(16),
      child: Form(
        key: _formKey,
        child: ListView(
          children: [
            TextFormField(
              controller: _nombreController,
              decoration: const InputDecoration(labelText: "Nombre"),
              validator: (v) => v!.isEmpty ? "Campo requerido" : null,
            ),
            TextFormField(
              controller: _apellidoController,
              decoration: const InputDecoration(labelText: "Apellido"),
              validator: (v) => v!.isEmpty ? "Campo requerido" : null,
            ),
            TextFormField(
              controller: _gradoController,
              decoration: const InputDecoration(labelText: "Grado"),
              validator: (v) => v!.isEmpty ? "Campo requerido" : null,
            ),
            TextFormField(
              controller: _seccionController,
              decoration: const InputDecoration(labelText: "Sección"),
              validator: (v) => v!.isEmpty ? "Campo requerido" : null,
            ),
            DropdownButtonFormField<String>(
              initialValue: _sexo,
              decoration: const InputDecoration(labelText: "Sexo"),
              items: const [
                DropdownMenuItem(value: "M", child: Text("Masculino")),
                DropdownMenuItem(value: "F", child: Text("Femenino")),
              ],
              onChanged: (v) => setState(() => _sexo = v),
              validator: (v) => v == null ? "Seleccione sexo" : null,
            ),
            const SizedBox(height: 20),
            _isLoading
                ? const Center(child: CircularProgressIndicator())
                : ElevatedButton(
                    onPressed: _submit,
                    child: const Text("Registrar Alumno"),
                  ),
          ],
        ),
      ),
    );
  }
}
