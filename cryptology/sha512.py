import hashlib

original_data = "helloo world" #helloo world

stored_hash = "c6ef89a0c76f0e15a922e26a153c1113c9f4351a95e0029335b865ecf1c90c638711a45eb626d8132886427762299393b1a17f25ffcafb00fa9ad9dc80df1e26"

calculated_hash = hashlib.sha512(
    original_data.encode("utf-8")
).hexdigest()

if calculated_hash == stored_hash:
    print("SHA512 : Data verified!")
else:
    print("SHA512 : Data does not match!")