import 'package:http/http.dart' as http;
import 'dart:convert';
import 'constants/api_endpoints.dart';

class ApiService {
  // GET
  static Future<dynamic> get(String endpoint, String token) async {
    final response = await http.get(
      Uri.parse(ApiEndpoints.baseUrl + endpoint),
      headers: {
        'Content-Type': 'application/json',
        'Authorization': 'Bearer $token',
      },
    );
    return jsonDecode(response.body);
  }

  // POST
  static Future<dynamic> post(
    String endpoint,
    Map<String, dynamic> body, {
    String? token,
  }) async {
    final response = await http.post(
      Uri.parse(ApiEndpoints.baseUrl + endpoint),
      headers: {
        'Content-Type': 'application/json',
        if (token != null) 'Authorization': 'Bearer $token',
      },
      body: jsonEncode(body),
    );
    return jsonDecode(response.body);
  }

  // PUT
  static Future<dynamic> put(
    String endpoint,
    Map<String, dynamic> body,
    String token,
  ) async {
    final response = await http.put(
      Uri.parse(ApiEndpoints.baseUrl + endpoint),
      headers: {
        'Content-Type': 'application/json',
        'Authorization': 'Bearer $token',
      },
      body: jsonEncode(body),
    );
    return jsonDecode(response.body);
  }

  // DELETE
  static Future<dynamic> delete(String endpoint, String token) async {
    final response = await http.delete(
      Uri.parse(ApiEndpoints.baseUrl + endpoint),
      headers: {
        'Content-Type': 'application/json',
        'Authorization': 'Bearer $token',
      },
    );
    return jsonDecode(response.body);
  }
}
