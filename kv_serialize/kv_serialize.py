import json

CHUNK_SIZE = 1024
ESCAPE_CHAR = "\\"
KV_DELIM = ":"
SEP = ","
LEFT_B = "{"
RIGHT_B = "}"
STR_Q = '"'
special_chars = {
    KV_DELIM,
    SEP,
    LEFT_B,
    RIGHT_B,
    ESCAPE_CHAR,
    STR_Q,
}

SUPP_VALUE_T = int | str
STORE_T = dict[str, SUPP_VALUE_T]


def escapec(c: str) -> str:
    if c in special_chars:
        return ESCAPE_CHAR + c
    return c


def escape(s: str) -> str:
    return "".join(escapec(c) for c in s)


def serialize(kv_store: STORE_T) -> bytes:
    return json.dumps(kv_store).encode("utf-8")


def ser_value(data: SUPP_VALUE_T) -> str:
    if isinstance(data, str):
        return f"{STR_Q}{escape(data)}{STR_Q}"
    else:
        return str(data)


def ser_str(data: STORE_T) -> str:
    return (
        LEFT_B
        + SEP.join(ser_value(k) + KV_DELIM + ser_value(v) for k, v in data.items())
        + RIGHT_B
    )


def manual_serialize(kv_store: STORE_T) -> bytes:
    return ser_str(kv_store).encode("utf-8")


def read_str(data: str, i: int) -> tuple[str, int]:
    res = ""
    while i < len(data) - 1:
        c = data[i]
        if c == STR_Q:
            i += 1
            break
        if c == ESCAPE_CHAR:
            assert i < len(data) - 1, "invalid escape seq"
            assert data[i + 1] in special_chars, f"invalid escape sequnce {data[i:i+2]}"
            c = data[i + 1]
            i += 1
        res += c
        i += 1
    return res, i


def read_int(data: str, i: int) -> tuple[int, int]:
    val = 0
    sign = 1
    if data[i] == "-":
        sign = -1
        i += 1
    while i < len(data) - 1 and data[i].isdigit():
        val *= 10
        val += int(data[i])
        i += 1
    assert i == len(data) - 1 or data[i] in {
        SEP,
        RIGHT_B,
    }, f"invalid char {data[i]} @ {i}"  # technically we don't need the right b
    val *= sign
    return val, i


def read_val(data: str, i: int) -> tuple[SUPP_VALUE_T, int]:
    if data[i] == STR_Q:
        return read_str(data, i + 1)
    else:
        return read_int(data, i)


def read_kv(data: str, i: int) -> tuple[str, SUPP_VALUE_T, int]:
    value = ""
    key, i = read_str(data, i)
    assert i < len(data) - 1, "incomplete key value pair"
    assert (
        data[i] == KV_DELIM
    ), f"key vaue delim {KV_DELIM} not found at idx {i} found {data[i]}"
    value, i = read_val(data, i + 1)
    return key, value, i


def des_str(data: str) -> STORE_T:
    if data[0] != "{" or data[-1] != "}":
        raise ValueError(
            "object should start with { and end with } starts with: "
            + data[0]
            + " ends with: "
            + data[-1]
        )
    res: STORE_T = {}
    i: int = 1
    while i < len(data) - 1:
        c = data[i]
        if c in special_chars and c != ESCAPE_CHAR:
            if c == STR_Q:
                k, v, i = read_kv(data, i + 1)
                res[k] = v
                assert k is not None, f"missing key around {i}"
                assert v is not None, f"missing value around {i}"
                assert (
                    data[i] == SEP or i == len(data) - 1
                ), f"missing separator around {i} {data[i]}"
            elif c == LEFT_B or c == RIGHT_B:
                raise NotImplementedError("sub-objects not yet supported")
            elif c == SEP:
                i += 1
                pass  # in this case we don't really need separators
            else:
                raise ValueError(f"invalid char at {i} {c} ({ord(c)})")
        else:
            raise ValueError(f"invalid char at {i} {c} ({ord(c)})")
        i += 1
    return res


def manual_deserialize(s: bytes) -> STORE_T:
    return des_str(s.decode("utf-8"))


def serialize_chunked(kv_store: STORE_T, base_path: str):
    """
    Serializes a KV store into chunked files.
    """
    # data_bytes = serialize(kv_store, base_path)
    data_bytes = manual_serialize(kv_store)
    total_chunks = (len(data_bytes) + CHUNK_SIZE - 1) // CHUNK_SIZE

    metadata = {"total_chunks": total_chunks}
    with open(f"{base_path}_metadata.json", "w") as f:
        json.dump(metadata, f)

    for i in range(total_chunks):
        chunk = data_bytes[i * CHUNK_SIZE : (i + 1) * CHUNK_SIZE]
        with open(f"{base_path}_chunk_{i}", "wb") as f:
            f.write(chunk)


def deserialize_chunked(base_path: str):
    """
    Deserializes a chunked KV store from files.
    """
    with open(f"{base_path}_metadata.json", "r") as f:
        metadata = json.load(f)

    data_bytes = bytearray()
    for i in range(metadata["total_chunks"]):
        with open(f"{base_path}_chunk_{i}", "rb") as f:
            data_bytes.extend(f.read())

    # return json.loads(data_bytes.decode("utf-8"))
    return manual_deserialize(data_bytes)
