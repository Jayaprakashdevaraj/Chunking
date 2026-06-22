def parse_text(stream) -> list:
    return [stream.read().decode('utf-8') if hasattr(stream, 'read') else str(stream)]
