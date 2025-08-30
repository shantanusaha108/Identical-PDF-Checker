import hashlib

# Function to calculate hash of a file
def hash_file(filename):

    h = hashlib.sha1()

 
    with open(filename, 'rb') as file:
        chunk = file.read(1024)
        while chunk:
            h.update(chunk)
            chunk = file.read(1024)

    return h.hexdigest()


# Function to compare two files
def compare_pdfs(file1, file2):
    hash1 = hash_file(file1)
    hash2 = hash_file(file2)

    print(f"Hash of {file1}: {hash1}")
    print(f"Hash of {file2}: {hash2}")

    if hash1 == hash2:
        print("The PDF documents are IDENTICAL.")
    else:
        print("The PDF documents are DIFFERENT.")



if __name__ == "__main__":
    compare_pdfs("file1.pdf", "file2.pdf")
