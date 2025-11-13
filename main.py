from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
import uvicorn

app = FastAPI()


class Data(BaseModel):
    text: str
    offset: int
    mode: str


@app.get("/test")
def get_test():
    return {"msg": "hi from test"}


@app.get("/test/")
def adding_name_to_file(text):
    with open("names.txt", "a") as f:
        f.write(text)
        print("added name to names.txt")


@app.post("/caesar/")
def encryption_by_caesar(data: Data):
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
    return encrypt


@app.post("/fence/decrypt")
def post_decrypted_by_fence(d: Data):
    data = d.text
    even = ""
    not_even = ""
    for char in range(len(data)):
        if char % 2 == 0:



if __name__ == "__main__":
    uvicorn.run(app, host="localhost", port=8000)
