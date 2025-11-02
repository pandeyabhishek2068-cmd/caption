from config import AP_API_KEY as key
import requests
import time

MODEL_ID = "nlpconnect/vit-gpt2-image-captioning"
API_URL = f"https://api-inference.huggingface.co/models/{MODEL_ID}"


headers = {
    "Authorization":f"Bearer {key}"
}

def caption():
    img = "sss"
    try:
        with open(img, "rb") as f:
            main = f.read()
            responce = requests.post(API_URL, headers=headers, data=img)
            result = responce.json()
    except Exception as e:
        print("ERROR")
        return

    caption = result[0].get("Generated text", "No caption")
    print(caption)
    


caption()