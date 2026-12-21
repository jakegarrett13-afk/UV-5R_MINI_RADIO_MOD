"""Make a file that puts the factory firmware back on a UV-5R Mini that runs this custom firmware.

Usage: py make_back_to_stock.py CUSTOM.ufw STOCK_V0.05.ufw OUT.ufw
  CUSTOM.ufw       one of this project's images (firmware/mini-native-nNN.ufw)
  STOCK_V0.05.ufw  the factory V0.05 file for 5RMINI NRFB radios. It is Baofeng's, so it isn't included here.
Then flash OUT.ufw with mini_fw_update.py and the SHA-256 this script prints.

The radio refuses the plain factory file (RESULT 0x86, nothing erased), so its flash.bin goes into our file's container:
only flash.bin and the three CRCs that cover it change. Method and original script by lllSANTOSlll (GitHub issue 8),
who used it to go from N39 back to V0.05; a second user confirmed it. It doesn't help a radio whose loader ends in 0x88
because its factory data doesn't match: the factory file has the same check.
"""
import hashlib
import struct
import sys

STOCK_SHA = "054bddccd181b615b6f367179fada95f67b4f1b8611153e4f3d2836b86222772"    # stock-nrfb-v0.05-hw1.7.ufw
RESULT_SHA = "6d5e478d4aa6ff80324d766289d5f9ba4e1377404cfc8665abf13d5f1fad0322"   # the file users went back with
F_OFF, F_SIZE = 0x200, 0x7B000


def enc(b, key=0xFFFF):
    out, k = bytearray(len(b)), key
    for i, x in enumerate(b):
        out[i] = x ^ (k & 0xFF)
        k = ((k << 1) ^ (0x1021 if k & 0x8000 else 0)) & 0xFFFF
    return bytes(out)


def crc16(d, c=0):
    for b in d:
        c ^= b << 8
        for _ in range(8):
            c = ((c << 1) ^ 0x1021) & 0xFFFF if c & 0x8000 else (c << 1) & 0xFFFF
    return c


def load(path):
    u = open(path, "rb").read()
    if len(u) < F_OFF + F_SIZE:
        raise SystemExit(f"{path}: too short to be a radio firmware file")
    hdr = enc(u[:0x40])
    count = struct.unpack_from("<H", hdr, 8)[0]
    if not 1 <= count <= 5:
        raise SystemExit(f"{path}: not a .ufw file for this radio")
    ents = [bytearray(enc(u[0x40 + i * 0x50:0x90 + i * 0x50])) for i in range(count)]
    fe = next((e for e in ents if e[0x40:0x49] == b"flash.bin"), None)
    if fe is None or struct.unpack_from("<II", fe, 8) != (F_OFF, F_SIZE):
        raise SystemExit(f"{path}: no flash.bin where this radio has it")
    data = u[F_OFF:F_OFF + F_SIZE]
    if struct.unpack_from("<H", fe, 4)[0] != crc16(data):
        raise SystemExit(f"{path}: damaged (flash.bin CRC does not match)")
    return u, hdr, ents, fe, data


def repack(container, donor):
    u, hdr, ents, fe, _ = load(container)
    data = load(donor)[4]
    u, hdr = bytearray(u), bytearray(hdr)
    u[F_OFF:F_OFF + F_SIZE] = data
    struct.pack_into("<H", fe, 4, crc16(data))
    for i, e in enumerate(ents):
        u[0x40 + i * 0x50:0x90 + i * 0x50] = enc(bytes(e))
    struct.pack_into("<H", hdr, 2, crc16(u[0x40:0x40 + len(ents) * 0x50]))
    struct.pack_into("<H", hdr, 0, crc16(hdr[2:]))
    u[:0x40] = enc(bytes(hdr))
    return bytes(u)


def main():
    if len(sys.argv) != 4:
        raise SystemExit(__doc__)
    custom, stock, out = sys.argv[1:4]
    got = hashlib.sha256(open(stock, "rb").read()).hexdigest()
    if got != STOCK_SHA:
        raise SystemExit(f"{stock} is not the known V0.05 factory file.\n  its SHA-256: {got}\n  expected:    {STOCK_SHA}\nNothing was written.")
    if repack(custom, custom) != open(custom, "rb").read():
        raise SystemExit(f"{custom}: self-test failed (repacking it unchanged doesn't give the same file). Nothing was written.")
    img = repack(custom, stock)
    sha = hashlib.sha256(img).hexdigest()
    if sha != RESULT_SHA:
        raise SystemExit(f"The result ({sha}) is not the file that is known to work ({RESULT_SHA}). Nothing was written.")
    open(out, "wb").write(img)
    print(f"wrote {out}, {len(img)} bytes\nSHA-256 for mini_fw_update.py: {sha}")


if __name__ == "__main__":
    main()
