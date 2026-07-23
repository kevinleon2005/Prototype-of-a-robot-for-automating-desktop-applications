def sanitize_auth_body(body: dict, mask="***") -> dict:
    """Encripta campos sensibles (token, password, base64) en la respuesta de backend."""
    if not isinstance(body, dict):
        return body
    
    def _sanitize_dict(obj):
        """Recursivamente busca y encripta campos sensibles."""
        if not isinstance(obj, dict):
            return obj
        
        result = dict(obj)
        for key, value in result.items():
            # Encriptar token
            if key.lower() == "token" and isinstance(value, str):
                result[key] = mask
            # Encriptar password
            elif key.lower() == "password" and isinstance(value, str):
                result[key] = mask
            # Encriptar base64 (campos con cadenas muy largas)
            elif key.lower() == "base64" and isinstance(value, str) and len(value) > 100:
                result[key] = f"{mask} (Base64: {len(value)} caracteres)"
            # Recursión en dict anidados
            elif isinstance(value, dict):
                result[key] = _sanitize_dict(value)
            # Recursión en listas
            elif isinstance(value, list):
                result[key] = [_sanitize_dict(item) if isinstance(item, dict) else item for item in value]
        
        return result
    
    return _sanitize_dict(body)