## Keenetic Challenge-Response Authentication (Python)

This module automates login to Keenetic routers using their proprietary challenge-response authentication.  
It handles the initial handshake, performs double hashing (MD5 + SHA-256) as required by the Keenetic firmware,  
and returns an authenticated `requests.Session` ready for further API calls.

### How it works
1. `GET /auth` → receive challenge token and realm from response headers.  
2. Compute:
   - `md5_hash = MD5(login:realm:password)`
   - `sha256_hash = SHA256(token + md5_hash)`
3. `POST /auth` with `login` and `sha256_hash` in JSON body.  
4. Use returned cookies in a persistent HTTP session.

### Authentication flow
```
Client Keenetic Router
| GET /auth | 
|------------------------------>|
| X-NDM-Challenge, Realm |
|<------------------------------|
| MD5(login:realm:password) |
| SHA256(token + md5_hash) |
| POST /auth (JSON) |
|------------------------------>|
| Auth OK + cookies |
|<------------------------------|
```

### Usage
```
from ndm_auth import create_session

base_url = '172.17.0.1:8080'
session = create_session(base_url, 'admin', 'my_strong_pass')
target_url = f"http://{base_url}/rci/ip/hotspot/host/" 
client_host_data = session.get(target_url)
print(client_host_data.json())
```
