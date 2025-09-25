def main():
    filename = input("File name: ").strip().lower()
    types = {
        ".gif": "image/gif",
        ".jpg": "image/jpeg",
        ".jpeg": "image/jpeg",
        ".png": "image/png",
        ".pdf": "application/pdf",
        ".txt": "text/plain",
        ".zip": "application/zip",
    }
    for ext, mime in types.items():
        if filename.endswith(ext):
            print(mime)
            return
    print("application/octet-stream")


if __name__ == "__main__":
    main()
