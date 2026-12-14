import hashlib

original_data = "hellooooooooooooooooooooooooooooooooooooooooooooooooooooooooooooooasdcbjaidcs vsdjbhds jncvbmn cdsbhjfbndscv bns mnnbm dhjbdsbmnfzmn  nzxmn cvdbmn,sdmnbcmn,dscmn zxnmvcnbmdsbvasajdasdjaehjbfewuihwehjbewifnebfdshjbcjdsibfdhyuiefbewuihfewuifdnwehjkbchjabnsahdasifnsdkjsvndsvnsdjknfeifhewiufhewifbndsnmfbedsdhjkfbewuifh" #helloo world

stored_hash = "bcd44233d945d5d087b17cc7f4e38873"

calculated_hash = hashlib.md5(
    original_data.encode("utf-8")
).hexdigest()

if calculated_hash == stored_hash:
    print("MD5 : Data verified!")
else:
    print("MD5 : Data does not match!")