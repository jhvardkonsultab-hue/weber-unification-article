#!/usr/bin/env python3
"""Extract text from Apple Pages .iwa files using snappy decompression."""
import struct
import snappy
import os
import re

def decompress_iwa(data):
    """IWA files have a custom framing: chunks with headers."""
    result = b""
    pos = 0
    while pos < len(data):
        if pos + 1 > len(data):
            break
        chunk_type = data[pos]
        pos += 1
        # Read varint for size
        size = 0
        shift = 0
        while pos < len(data):
            b = data[pos]
            pos += 1
            size |= (b & 0x7f) << shift
            shift += 7
            if not (b & 0x80):
                break
        if pos + size > len(data):
            break
        chunk = data[pos:pos+size]
        pos += size
        if chunk_type == 0:
            try:
                result += snappy.decompress(chunk)
            except:
                result += chunk
        else:
            result += chunk
    return result

def extract_text_from_protobuf(data):
    """Extract string fields from raw protobuf data."""
    texts = []
    pos = 0
    while pos < len(data):
        if pos >= len(data):
            break
        try:
            byte = data[pos]
            field_number = byte >> 3
            wire_type = byte & 0x07
            pos += 1

            if wire_type == 0:  # varint
                while pos < len(data) and data[pos] & 0x80:
                    pos += 1
                pos += 1
            elif wire_type == 1:  # 64-bit
                pos += 8
            elif wire_type == 2:  # length-delimited
                # read varint length
                length = 0
                shift = 0
                while pos < len(data) and data[pos] & 0x80:
                    length |= (data[pos] & 0x7f) << shift
                    shift += 7
                    pos += 1
                if pos < len(data):
                    length |= (data[pos] & 0x7f) << shift
                    pos += 1

                if length > 0 and pos + length <= len(data):
                    segment = data[pos:pos+length]
                    try:
                        text = segment.decode('utf-8')
                        # Filter: must contain actual text characters, not just binary
                        if len(text) > 1 and any(c.isalpha() for c in text) and not any(ord(c) < 9 for c in text):
                            texts.append(text)
                    except:
                        pass
                    pos += length
                else:
                    pos += max(length, 0)
            elif wire_type == 5:  # 32-bit
                pos += 4
            else:
                pos += 1
        except:
            pos += 1
    return texts

iwa_dir = "/sessions/zen-stoic-cerf/pages_extract/Index/"
all_texts = []

for fname in sorted(os.listdir(iwa_dir)):
    if fname.endswith('.iwa'):
        fpath = os.path.join(iwa_dir, fname)
        with open(fpath, 'rb') as f:
            raw = f.read()
        try:
            decompressed = decompress_iwa(raw)
            texts = extract_text_from_protobuf(decompressed)
            for t in texts:
                # Filter out very short or obviously non-text strings
                clean = t.strip()
                if len(clean) > 2:
                    all_texts.append(clean)
        except Exception as e:
            print(f"Error with {fname}: {e}")

# Write out
with open("/sessions/zen-stoic-cerf/pages_text.txt", "w") as f:
    for t in all_texts:
        f.write(t + "\n")

print(f"Extracted {len(all_texts)} text segments")
