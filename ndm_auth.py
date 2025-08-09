import requests  # Import HTTP request library
import hashlib   # Import hashing library for MD5/SHA256
import json      # Import JSON handling library
from getpass import getpass  # Import function to securely input password

def get_cred():
    login = input("Введите логин: ") or "admin"  # Prompt for login or use "admin" if empty
    password = getpass("Введите пароль: ")       # Prompt for password without echo
    return {
        "login": login,                          # Return entered login
        "password": password                     # Return entered password
    }

def create_session(base_url = "192.168.1.1", login = None, password = None):
    if not login or not password:                # If login/password not provided
        auth_data = get_cred()                   # Prompt user for credentials
    else:
        auth_data = {"login": login, "password": password}  # Use provided credentials

    log_ = auth_data['login']                    # Store login
    pass_ = auth_data['password']                # Store password
    
    auth_url = f"http://{base_url}/auth"         # Build authentication URL
    response = requests.get(auth_url)            # Send initial GET request to get challenge/realm
    token = response.headers.get('X-NDM-Challenge')  # Get challenge token from headers
    realm = response.headers.get('X-NDM-Realm')      # Get authentication realm from headers
    cookies = response.cookies.get_dict()            # Save cookies from response
    
    raw_data = f"{log_}:{realm}:{pass_}"         # Prepare raw login:realm:password string
    md5_hash = hashlib.md5(raw_data.encode('utf-8')).hexdigest()  # Calculate MD5 hash
    sha256_hash = hashlib.sha256(f"{token}{md5_hash}".encode('utf-8')).hexdigest()  # Calculate final SHA256 hash

    data = {
        "login": auth_data['login'],             # Include login in request body
        "password": sha256_hash                  # Include hashed password in request body
    }
    
    post_body = json.dumps(data)                 # Convert data to JSON string
    init_session = requests.Session()            # Create a persistent HTTP session
    init_session.cookies.update(cookies)         # Set cookies from initial GET request
    headers = {'Content-Type': 'application/json'}  # Set JSON content type
    init_session.post(auth_url, data=post_body, headers=headers)  # Send POST request to authenticate

    return init_session                          # Return authenticated session

if __name__ == "__main__":
    session = create_session()                   # Create session with user credentials
    print("session created:", session)           
