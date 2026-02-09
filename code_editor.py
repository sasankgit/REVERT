def change_background(file_path, new_image):
    with open(file_path, "r") as f:
        code = f.read()

    code = code.replace("background-image:", f"background-image: url({new_image})")

    with open(file_path, "w") as f:
        f.write(code)
