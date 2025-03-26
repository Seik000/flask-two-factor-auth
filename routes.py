from flask import Blueprint, request, jsonify
from werkzeug.security import generate_password_hash
import pyotp
import jwt
from models import User, db

routes = Blueprint('routes', __name__)

@routes.route('/register', methods=['POST'])
def register():
    data = request.json
    hashed_password = generate_password_hash(data['password'], method='sha256')
    twofa_secret = pyotp.random_base32()
    new_user = User(username=data['username'], password=hashed_password, twofa_secret=twofa_secret)
    db.session.add(new_user)
    db.session.commit()

    # Generate OTP URI for Google Authenticator
    otp_uri = pyotp.TOTP(twofa_secret).provisioning_uri(name=data['username'], issuer_name="FlaskApp")
    return jsonify({'message': 'User registered!', 'otp_uri': otp_uri})
