import pandas as pd
import chardet
import os

files_to_convert = [
    "靳家梁.csv",
    "_gtjjlfgdzf_myse4_0_202512__202601191147.csv"
]

def convert_to_utf8(file_path):
    if not os.path.exists(file_path):
        print(f"File not found: {file_path}")
        return

    # Detect encoding
    with open(file_path, 'rb') as f:
        raw = f.read(10000)
        result = chardet.detect(raw)
        encoding = result['encoding']
        print(f"Detected encoding for {file_path}: {encoding}")

    # Read and Write
    try:
        # Try reading with detected encoding, fallback to GBK if it looks like GB2312/GBK
        if encoding.lower() in ['gb2312', 'gbk', 'gb18030']:
            try:
                content = pd.read_csv(file_path, encoding='gbk')
            except:
                 content = pd.read_csv(file_path, encoding=encoding)
        else:
             # Try utf-8 first, then encoding
             try:
                 content = pd.read_csv(file_path, encoding='utf-8')
                 print(f"{file_path} is already valid UTF-8 (or ASCII compatible).")
                 # Force save as utf-8 anyway to be sure
             except UnicodeDecodeError:
                 content = pd.read_csv(file_path, encoding=encoding)

        # Save as UTF-8
        content.to_csv(file_path, index=False, encoding='utf-8')
        print(f"Successfully converted {file_path} to UTF-8")

    except Exception as e:
        print(f"Failed to convert {file_path}: {e}")

for f in files_to_convert:
    convert_to_utf8(f)
