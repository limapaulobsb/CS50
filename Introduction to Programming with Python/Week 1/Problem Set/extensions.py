# https://developer.mozilla.org/en-US/docs/Web/HTTP/Basics_of_HTTP/MIME_types/Common_types


def main():
    file_name = input("Enter the name of the file: ").strip()
    print(get_media_type(file_name))


def get_media_type(file_name):
    if "." in file_name:
        file_extension = file_name.lower().split(".")[-1]
        match file_extension:
            case "gif":
                return "image/gif"
            case "jpg" | "jpeg":
                return "image/jpeg"
            case "png":
                return "image/png"
            case "pdf":
                return "application/pdf"
            case "txt":
                return "text/plain"
            case "zip":
                return "application/zip"
            case _:
                return "application/octet-stream"
    else:
        return "application/octet-stream"


main()
