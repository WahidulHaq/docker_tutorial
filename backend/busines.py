# import nam
def get_data():
    with open('name.txt', 'r') as file:
        name = file.read()
        names = name.splitlines()
    return names
