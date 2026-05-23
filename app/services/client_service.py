import os

DATA_PATH = "data"


def get_all_clients():
    clients = []

    for folder in os.listdir(DATA_PATH):
        path = os.path.join(DATA_PATH, folder)

        if os.path.isdir(path):
            client_id = folder.lower()
            client_name = folder.replace("_", " ")
            clients.append({
                "client_id": client_id,
                "client_name": client_name
            })

    # sort alphabetically
    clients = sorted(clients, key=lambda x: x["client_name"])

    return clients