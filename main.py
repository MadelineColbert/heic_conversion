import pillow_heif
from PIL import Image
import os

def load_image(path):
    heic_im = pillow_heif.read_heif(path)
    image = Image.frombytes(
        heic_im.mode,
        heic_im.size,
        heic_im.data,
        "raw"
    )
    return image

def save_image(image, write_path):
    image.save(write_path, format("jpeg"))

def convert_images(read_path, write_path):
    #OS Walk: (path_to_folder, list_of_dictionaries, list_of_files)
    for path in os.walk(read_path):
        path_to_point = path[0]
        folders = path[1]
        files = path[2]
        errors = []
        
        for folder in folders:
            curr_path = path_to_point[len(read_path)+1:]
            try:
                os.mkdir(os.path.join(write_path, curr_path, folder))
            except:
                print("Directory is already made")


        for file in files:
            if file.split(".")[-1].lower() == "heic":
                f = os.path.join(path_to_point, file)
                path_from_root = f[len(read_path)+1:]
                no_heic = ".".join(path_from_root.split(".")[:-1]) + ".jpeg"
                write_file = os.path.join(write_path, no_heic)
                
                if os.path.isfile(write_file):
                    continue
                try:
                    image = load_image(f)
                    save_image(image, write_file)
                except Exception as e:
                    print(e)
                    errors.append(f)

    return errors


def check(read_path, write_path):
    for path in os.walk(read_path):
        path_to_point = path[0]
        for file in path[2]:
            if file.split(".")[-1].lower() == "heic":
                f = os.path.join(path_to_point, file)
                path_from_root = f[len(read_path)+1:]
                no_heic = ".".join(path_from_root.split(".")[:-1]) + ".jpeg"
                write_file = os.path.join(write_path, no_heic)

                if not os.path.isfile(write_file):
                    print(f)
    
    path_dict = {}

    for path in os.walk(read_path):
        path_to_point = path[0]
        path_from_root = path_to_point[len(read_path)+1:]
        if path_dict.get(path_from_root) == None:
            path_dict[path_from_root] = {}
        path_dict[path_from_root]["READ"] = len([f for f in path[2] if f.split(".")[-1].lower() == "heic"])

    for path in os.walk(write_path):
        path_to_point = path[0]
        path_from_root = path_to_point[len(write_path)+1:]
        if path_dict.get(path_from_root) == None:
            path_dict[path_from_root] = {}
        print(path_from_root, path_dict[path_from_root].get("READ")-len(path[2])) 


def main():
    READ_PATH = "./photos"
    WRITE_PATH = "./convert"
    errors = convert_images(READ_PATH, WRITE_PATH)
    print(errors)
    check(READ_PATH, WRITE_PATH)

if __name__ == "__main__":
    main()
