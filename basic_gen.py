import time
import jwt

# start = time.time()
# time.sleep(2)
# end = time.time()
# print(f"Execution time: {end - start} seconds")




SECRET_KEY = "cwijoocwopkcwpokpokp9kmö"
# ALGORITHM = "HS256"
header = {
    "alg": "HS256",
    "typ": "JWT"
}
payload = {
    "username": "testuser",
    "age": 333,
    "exp": int(time.time()) + 60 * 60
}

encoded_token = jwt.encode(payload=payload, key=SECRET_KEY, algorithm=header["alg"], headers=header)
print(f"Encoded JWT: {encoded_token}")

decoded_token = jwt.decode(jwt=encoded_token, key=SECRET_KEY, algorithms=[header["alg"]])
print(f"Decoded JWT: {decoded_token}")