from flask import Flask, request, jsonify
from datetime import datetime
import math

app = Flask(__name__)


def format_data(data_list, format_by):
    if not isinstance(data_list, list):
        raise ValueError("Data must be a list.")

    if format_by not in ("text", "number", "date"):
        raise ValueError("Format type must be text, number, or date.")

    formatted_list = []

    for value in data_list:
        if format_by == "text":
            if not isinstance(value, str):
                raise ValueError("All items must be text.")

            new_value = " ".join(value.split()).title()

        elif format_by == "number":
            if type(value) not in (str, int, float):
                raise ValueError("All items must be numbers or numeric text.")

            if type(value) == int:
                new_value = value
            else:
                if type(value) == str:
                    try:
                        new_value = int(value)
                    except ValueError:
                        new_value = float(value)
                else:
                    new_value = value

                if type(new_value) == float:
                    if not math.isfinite(new_value):
                        raise ValueError("Numbers must be finite.")
                    if new_value.is_integer():
                        new_value = int(new_value)

        elif format_by == "date":
            if not isinstance(value, str):
                raise ValueError("Dates must be text.")

            try:
                new_value = datetime.strptime(value.strip(), "%m/%d/%Y")
            except ValueError:
                new_value = datetime.strptime(value.strip(), "%Y-%m-%d")

            new_value = new_value.strftime("%Y-%m-%d")

        formatted_list.append(new_value)

    return formatted_list


@app.route("/format", methods=["POST"])
def format_request():
    request_data = request.get_json(silent=True)
    print("Request:", request_data, flush=True)

    try:
        if not isinstance(request_data, dict):
            raise ValueError("Request must be a JSON object.")

        formatted_list = format_data(
            request_data.get("data"),
            request_data.get("format_type")
        )

        response_data = {
            "status": "success",
            "formatted_data": formatted_list
        }

        http_status = 200

    except (ValueError, OverflowError) as error:
        response_data = {
            "status": "error",
            "message": str(error)
        }

        http_status = 400

    print("Response:", response_data, flush=True)

    return jsonify(response_data), http_status


if __name__ == "__main__":
    app.run(host="127.0.0.1", port=5006)
