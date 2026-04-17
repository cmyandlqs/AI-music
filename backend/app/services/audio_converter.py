class AudioConverter:
    """音频格式转换服务"""

    @staticmethod
    def hex_to_bytes(hex_string: str) -> bytes:
        try:
            return bytes.fromhex(hex_string)
        except ValueError as e:
            raise ValueError(f"Invalid hex data: {e}") from e

    @staticmethod
    def bytes_to_hex(data: bytes) -> str:
        return data.hex()

    @staticmethod
    def validate_mp3_header(data: bytes) -> bool:
        if data[:3] == b"ID3":
            return True
        if data[:2] in (b"\xff\xfb", b"\xff\xfa"):
            return True
        return False
