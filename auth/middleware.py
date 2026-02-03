from functools import wraps

from flask import current_app, jsonify, request
from jose import jwt

from config import Config


def token_required(f):
    @wraps(f)
    def decorated(*args, **kwargs):
        # Check for Authorization header
        auth_header = request.headers.get("Authorization")

        # Simulación mode for development
        if not auth_header and current_app.config.get("DEBUG", False):
            return f(current_user_id=Config.TEST_USER_ID, *args, **kwargs)

        if not auth_header:
            return jsonify({"error": "Authorization header is required"}), 401

        try:
            # Extract token from Bearer header
            token = auth_header.split(" ")[1] if " " in auth_header else auth_header

            # Verify JWT token with Clerk public key
            public_key = Config.CLERK_JWT_PUBLIC_KEY
            if not public_key:
                return jsonify({"error": "Server configuration error"}), 500

            payload = jwt.decode(
                token, public_key, algorithms=["RS256"], audience=["api"]
            )

            # Extract user ID from token
            current_user_id = payload.get("sub")
            if not current_user_id:
                return jsonify({"error": "Invalid token: missing user ID"}), 401

            return f(current_user_id=current_user_id, *args, **kwargs)

        except jwt.ExpiredSignatureError:
            return jsonify({"error": "Token has expired"}), 401
        except jwt.JWTError as e:
            return jsonify({"error": f"Invalid token: {str(e)}"}), 401
        except Exception as e:
            return jsonify({"error": f"Authentication error: {str(e)}"}), 500

    return decorated
