# Run the book examples

Python 3 is sufficient for the desktop examples. No student accounts or online submissions are used.

```text
python examples/course_algorithms.py
python examples/check_examples.py
python examples/equipment_website.py
```

For the website, open the exact local address printed in the terminal. Stop it with Ctrl+C. It creates `examples/equipment-demo.sqlite3` containing fictional equipment. Existing rows are preserved by its initialisation routine. This small, read-only local server is a classroom learning example, not a public hosting configuration.

`microbit_sensor.py` is for the micro:bit Python editor and suitable low-voltage classroom hardware. The analogue reading is an uncalibrated sensor code, not automatically a temperature or physical unit. Its bounded list keeps only the latest 60 readings.

The algorithms state their expected domains in the book. Binary search assumes sorted data. Queue times assume nondecreasing non-negative arrivals and a non-negative duration. The traffic model assumes distinct valid cell positions and a positive road length. A classroom investigation can add input checks as a next exercise.
