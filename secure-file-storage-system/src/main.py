import getpass
from auth import initialize_database
from storage import store_file, retrieve_file

DB_NAME = "secure_storage.db"

def main():
    initialize_database(DB_NAME)
    print("Secure File Storage System Initialized")

    # Minimal demo flow
    file_path = input("Enter file path to encrypt: ")
    password = getpass.getpass("Password: ")
    store_file(DB_NAME, 1, file_path, password)
    print("File stored successfully")

if __name__ == "__main__":
    main()
