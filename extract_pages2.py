#!/usr/bin/env python3
"""Better extraction of text from Apple Pages IWA files."""
import snappy
import os
import re

def decompress_iwa_file(filepath):
    """Decompress a .iwa file (snappy-framed in Apple's custom format)."""
    with open(filepath, 'rb') as f:
        data = f.read()

    result = b""
    pos = 0
    while pos < len(data):
        if pos >= len(data):
            break
        # Read chunk type byte
        chunk_type = data[pos]
        pos += 1
        # Read varint for chunk size
        size = 0
        shift = 0
        while pos < len(data):
            b = data[pos]
            pos += 1
            size |= (b & 0x7f) << shift
            shift += 7
            if not (b & 0x80):
                break
        if size <= 0 or pos + size > len(data):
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

def extract_strings(data, min_len=4):
    """Extract all UTF-8 strings from binary data, longer approach."""
    strings = []
    i = 0
    n = len(data)

    while i < n:
        # Look for length-delimited protobuf fields (wire type 2)
        # that contain UTF-8 text
        b = data[i]
        wire_type = b & 0x07

        if wire_type == 2:
            # Skip field tag
            j = i + 1
            # Skip additional tag bytes (varint)
            while j < n and data[j-1] & 0x80 and j < i + 5:
                j += 1

            # Read length varint
            length = 0
            shift = 0
            k = j
            while k < n:
                lb = data[k]
                k += 1
                length |= (lb & 0x7f) << shift
                shift += 7
                if not (lb & 0x80):
                    break

            if 4 < length < 10000 and k + length <= n:
                segment = data[k:k+length]
                try:
                    text = segment.decode('utf-8')
                    # Check it's actual text (>50% printable)
                    printable = sum(1 for c in text if c.isprintable() or c in '\n\r\t')
                    if printable > len(text) * 0.7 and any(c.isalpha() for c in text):
                        strings.append((k, text))
                except (UnicodeDecodeError, ValueError):
                    pass
        i += 1

    return strings

# Process all IWA files, focusing on Document.iwa which has the text
iwa_dir = "/sessions/zen-stoic-cerf/pages_extract/Index/"
all_strings = []

for fname in ['Document.iwa']:
    fpath = os.path.join(iwa_dir, fname)
    if not os.path.exists(fpath):
        continue

    decompressed = decompress_iwa_file(fpath)
    print(f"{fname}: {len(decompressed)} bytes decompressed")

    strings = extract_strings(decompressed)
    all_strings.extend(strings)

# Sort by position and deduplicate
all_strings.sort(key=lambda x: x[0])
seen = set()
unique = []
for pos, text in all_strings:
    t = text.strip()
    if t and t not in seen and len(t) > 3:
        seen.add(t)
        unique.append(t)

with open("/sessions/zen-stoic-cerf/pages_text2.txt", "w") as f:
    for t in unique:
        f.write(t + "\n---\n")

print(f"Extracted {len(unique)} unique text segments")
# Show first 20 to check quality
for t in unique[:20]:
    preview = t[:100].replace('\n', '\\n')
    print(f"  [{len(t)}] {preview}")
