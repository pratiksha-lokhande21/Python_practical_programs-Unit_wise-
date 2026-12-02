try:
    f = open("student.txt", "r")

    print("File Name:", f.name)
    print("File Mode:", f.mode)

    print("Read:", f.read())

    f.seek(0)
    print("Readline:", f.readline())

    f.seek(0)
    print("Readlines:", f.readlines())

    print("Position:", f.tell())

    f.seek(0)
    print("After Seek:", f.read())

except FileNotFoundError:
    print("File not found")

except PermissionError:
    print("Permission denied")

else:
    print("File operation successful")

finally:
    try:
        f.close()
        print("File closed")
    except NameError:
        print("File was not opened")