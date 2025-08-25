FILEPATH = "names.txt"


def get_names(filepath=FILEPATH):
    """ Read names list in a txt file
    and returns the list.
    """
    with open(filepath, 'r') as file_local:
        names_local = file_local.readlines()
    return names_local


def write_names(names_local, filepath=FILEPATH):
    """ Write names list in the txt file."""
    with open(filepath, 'w') as file:
        file.writelines(names_local)