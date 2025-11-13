from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
import uvicorn

app = FastAPI()


class DataCaesar(BaseModel):
    text: str
    offset: int
    mode: str #Enter encrypt or decrypt

class DataFence(BaseModel):
    text : str


@app.get("/test")
def get_test():
    return {"msg": "hi from test"}


@app.get("/test/")
def adding_name_to_file(text):
    with open("names.txt", "a") as f:
        f.write(f"{text}\n")
        print(f"added {text} to names.txt")
        return {"name":text}



@app.post("/caesar/")
def encryption_by_caesar(data: DataCaesar):
    cipher_text = ""
    if data.mode == "encrypt":
        for ch in data.text:
            if ch.isalpha():
                ch = ord(ch) + data.offset
                if ch > ord('z'):
                    ch = ch % 26
            cipher_text += chr(ch)
        print("The text was successfully encrypted.")
        return {"encrypted_text": cipher_text}
    if data.mode == "decrypt":
        for ch in data.text:
            if ch.isalpha():
                ch = ord(ch) - data.offset
                if ch < ord('a'):
                    ch = ch + 26
                cipher_text += chr(ch)
        print("The text was successfully decrypted.")
        return {"decrypted_text": cipher_text}
    raise HTTPException(status_code=404, detail="Item not found")


@app.get("/fence/encrypt/")
def get_encryption_by_fence(text):
    data = "".join(text.split())
    even = ""
    not_even = ""
    for char in range(len(data)):
        if char % 2 == 0:
            even += data[char]
        else:
            not_even += data[char]
    encrypt = even + not_even
    print("The text was successfully encrypted.")
    return {"encrypted_text":encrypt}


@app.post("/fence/decrypt")
def post_decrypted_by_fence(d: DataFence):
    data = d.text
    decrypt = ""
    if len(data) % 2 == 0:
        even = data[0:(len(data) // 2)]
        not_even = data[(len(data) // 2):]
        for i in range(len(data) // 2):
            decrypt += even[i]
            decrypt += not_even[i]
        print("The text was successfully decrypted.")
        return {"decrypted":decrypt}
    else:
        even = data[0:(len(data) // 2) + 1]
        not_even = data[(len(data) // 2) + 1:]
        for i in range((len(data) // 2) + 1):
            decrypt += even[i]
            if i == (len(data) // 2):
                break
            else:
                decrypt += not_even[i]
        print("The text was successfully decrypted.")
        return {"decrypted":decrypt}



if __name__ == "__main__":
    uvicorn.run(app, host="localhost", port=8000)
