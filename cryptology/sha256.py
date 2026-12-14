import hashlib as h

original_data = "helloo world"  #helloo world

stored_hash = "671f53df225ff0c84208b7059e465a21f704d1404a37a632715b4e2bfa113fa4"

calculated_hash = h.sha256(
    original_data.encode("utf-8")
).hexdigest()

if calculated_hash == stored_hash:
    print("SHA256 : Data verified!")
else:
    print("SHA256 : Data does not match!")