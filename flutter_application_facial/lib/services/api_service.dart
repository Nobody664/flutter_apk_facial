import 'dart:convert';
import 'package:http/http.dart' as http;
import 'config.dart';

class ApiService {
  static const String baseUrl = Config.baseUrl;

  // Crear usuario
  static Future<Map<String, dynamic>> createUser(
      String username, String email, String password) async {
    final response = await http.post(
      Uri.parse("$baseUrl/users/"),
      headers: {"Content-Type": "application/json"},
      body: jsonEncode({
        "username": username,
        "email": email,
        "password": password,
      }),
    );
    return jsonDecode(response.body);
  }

  // Registrar alumno
  static Future<Map<String, dynamic>> registerAlumno(
      String nombre, String apellido, String grado, String seccion, String sexo, String rostroBase64) async {
    final response = await http.post(
      Uri.parse("$baseUrl/alumnos/"),
      headers: {"Content-Type": "application/json"},
      body: jsonEncode({
        "nombre": nombre,
        "apellido": apellido,
        "grado": grado,
        "seccion": seccion,
        "sexo": sexo,
        "rostro": rostroBase64,
      }),
    );
    return jsonDecode(response.body);
  }

  // Reportes
  static Future<List<dynamic>> getReportes() async {
    final response = await http.get(Uri.parse("$baseUrl/reportes/"));
    return jsonDecode(response.body);
  }
}
