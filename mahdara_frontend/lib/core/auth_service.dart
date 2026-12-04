import 'api_service.dart';
import 'constants/api_endpoints.dart';

class AuthService {
  // Login
  static Future<Map<String, dynamic>> login(
    String email,
    String password,
  ) async {
    final response = await ApiService.post(ApiEndpoints.login, {
      'email': email,
      'password': password,
    });
    return response;
  }
}
