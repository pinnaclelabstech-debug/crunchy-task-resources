"""The 'bad implementation' #1: how a junior dev encrypted product images.

    python bad_image_encrypt.py input.bmp output.bmp

It keeps the 54-byte BMP header so the file still opens in an image viewer,
and encrypts the pixel data with AES. What could go wrong?
"""
import sys

from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes

KEY = bytes.fromhex("000102030405060708090a0b0c0d0e0f")

data = open(sys.argv[1], "rb").read()
header, pixels = data[:54], data[54:]
pixels += b"\x00" * (-len(pixels) % 16)
enc = Cipher(algorithms.AES(KEY), modes.ECB()).encryptor()
open(sys.argv[2], "wb").write(header + enc.update(pixels) + enc.finalize())
