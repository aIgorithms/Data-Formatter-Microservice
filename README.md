# Data Formatter Microservice

This microservice takes a list of data and formats it into a consistent structure. It can format text, numbers, and dates depending on what the main program requests.

## Running Program

Make sure Python and Flask are installed before running the program.

```bash
python3 Data_Formatter_Microservice.py
```

The microservice runs on port 5006.

## Request

The main program sends a POST request to `http://127.0.0.1:5006/format`.

```json
{
    "data": ["pebble beach", "bayview golf"],
    "format_type": "text"
}
```

## Example of a response

The microservice returns the formatted data in JSON.

```json
{
    "formatted_data": ["Pebble Beach", "Bayview Golf"],
    "status": "success"
}
```

## Supported Formats

- Text
- Numbers
- Dates
