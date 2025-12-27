# Spiral Realm (Encryption Program)
# This program can only decrypt messages which are made using this program.
# the data will only save after quitting the program.

import random
import os
import json

code = "😂😱😩😜😂😊😍😒😘😁😎😋😙😗🥰😍😶‍🌫️🫡😕☹️🤑😡🤬🤮😽🙊🐯🐗🦊🐸🦄🐴🦙🐪🐄🐃🦌🦬🦑🐳🦭🐬🐚🐜🦋🎉✨🎋🎑🎄🎪🎡🧵🍕🍔🍟🌭🍿🧂🥚🍳🧇🥞🧈🥨🥙🥗🧀🍞"

def save_data(messages, keys, json_path):
    data = {
        "messages": messages,
        "keys": keys
    }
    with open(json_path, 'w') as file:
        json.dump(data, file, indent=2)

def load_data(json_path):
    if os.path.exists(json_path):
        with open(json_path, 'r') as file:
            data = json.load(file)
            return data.get("messages", []), data.get("keys", [])
    else:
        return [], []

def memory_clear(messages, keys):
    while len(messages) > 999:
        messages.pop(0)
        keys.pop(0)
    
def main():
    messeges = []
    keys = []
    json_path  = "sys.json"
    messeges, keys = load_data(json_path)  
     
    print("="*28)
    print("Welcome to ➿Spiral Realm!")
    print("="*28)
    print("Here, you can encrypt and decrypt messages.")      
    
       
    while True:
        
        system = input("\n➿Spiral Realm - What do you want to do? ('e' to encrypt/'d' to decrypt/'q' to quit): ").lower()

        if system == "e":

            message = input("\nEnter the message to encrypt: ")
            messeges.append(message)
            
            temp_key_list = []
            for _ in range(len(message)):
                temp_key_list.append(random.choice(code))
            
           
            new_key = ''.join(temp_key_list)
            
            keys.append(new_key)
            print(f"Encrypted message: {keys[-1]}") 

        elif system == "d":

            dec_message = input("\nEnter the code to decrypt: ")
            if dec_message in keys:
                keys_index = keys.index(dec_message)
                print(f"Decrypted message: {messeges[keys_index]}")
            else:
                print("Decryption failed. Incorrect code.")

        elif system == "admin": #for debugging purposes
            print(f"Messages: {messeges}")
            print(f"Keys: {keys}")
        elif system == "q":
            break

        else:
            print("\nInvalid option. Please choose again.")
        save_data(messeges, keys, json_path)

    memory_clear(messeges, keys)
    save_data(messeges, keys, json_path)
    print("Thank you for using ➿Spiral Realm")

if __name__ == "__main__":
    main()