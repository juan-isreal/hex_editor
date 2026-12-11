
def hexer(hex: str):
    clean_hex = "".join(hex.split())  # Remove all spaces and newlines
    if len(clean_hex) % 2 != 0:
        clean_hex += "0"  # Turns a dangling "4" into "40"
    data = bytes.fromhex(clean_hex)
    return data


def edit(hex, filename):
    raw = hexer(hex)
    with open(filename.split('.')[0], "wb") as f:
        f.write(raw)
