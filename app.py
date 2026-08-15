from flask import Flask, request

from rate_limiter import check_request

app = Flask(__name__)


@app.route("/request", methods=["POST"])
def read_date():

    data = request.get_json()

    err_dict = {"error": "client is required"}

    if "client" not in data:
        return err_dict, 400

    if data["client"] is None:
        return err_dict, 400

    if data["client"] == "":
        return err_dict, 400

    client = data["client"]

    print("client : ", client)

    result = check_request(client)

    if result["allowed"] == False:

        return result, 429

    else:

        return result, 200


if __name__ == "__main__":

    app.run(host="0.0.0.0", port=5000, debug=True)
