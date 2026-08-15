import time
import uuid

request_history = {}

return_dict = {}


def check_request(client):

    request_id = str(uuid.uuid4())

    print(request_id)

    # request_history = {}
    window = 10
    valid_times = []
    limit = 5

    if client not in request_history:
        request_history[client] = []

    current = time.time()

    print(current)

    # request_history[client].append(current)

    print(request_history)

    for req_time in request_history[client]:

        # Is req_time still within the last 10 seconds?
        if req_time > (current - window):
            # If yes → append it to valid_times
            valid_times.append(req_time)
            # valid_times.append(current)
            print("valid_time :", valid_times)

    if len(valid_times) < 5:
        # request_history[client].append(current)
        valid_times.append(current)
        request_history[client] = valid_times
        print("req history : ", request_history)

        # return request_id, True

        return_dict = {"request_id": request_id, "client": client, "allowed": True}

        return return_dict

    else:
        print("Blocked")
        # return request_id, False
        return_dict = {"request_id": request_id, "client": client, "allowed": False}

        return return_dict
