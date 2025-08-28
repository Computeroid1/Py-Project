import hashlib
from Crypto.Cipher import AES

def hash_key(key):
    """
    This function is used by the other two. It forms a hash from the given key in order to make
    it function as an AES key. This is needed because AES keys have to be certain length, but
    the master password lenght can vary.

    :param str key: encryption key as a string
    """

    hashed = hashlib.sha256()
    hashed.update(key.encode("utf-8"))
    return hashed.digest()

def decrypt_with_key(path, key):
    """
    Decrypts the file located at path using the given key. Returns the contents of the file
    as a string.

    :param str path: location of the encrypted file
    :param str key: encryption key as a string
    :return: contents of the encrypted file as a string
    """

    with open(path, "rb") as f:
        nonce = f.read(16)
        tag = f.read(16)
        ciphertext = f.read(-1)
    cipher = AES.new(hash_key(key), AES.MODE_EAX, nonce)
    return cipher.decrypt_and_verify(ciphertext, tag).decode("utf-8")

def encrypt_with_key(path, key, data):
    """
    Encrypts plain text data with the given encryption key and saves it to the file located at
    path.

    :param str path: location of the encrypted file
    :param str key: encryption key as a string
    :param str data: the data to be encrypted and written into the file
    """

    cipher = AES.new(hash_key(key), AES.MODE_EAX)
    ciphertext, tag = cipher.encrypt_and_digest(data.encode("utf-8"))
    with open(path, "wb") as f:
        f.write(cipher.nonce)
        f.write(tag)
        f.write(ciphertext)
