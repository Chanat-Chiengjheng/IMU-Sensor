# IMU Sensor Logger

Reads accelerometer and gyroscope data streamed over a serial connection and
saves it to a CSV file for later analysis.

## What it does

`src/imu_serial_logger.py` opens a serial port at 921600 baud and expects each
incoming line to be 7 comma-separated values: a timestamp followed by 3-axis
acceleration and 3-axis angular velocity (`t,ax,ay,az,gx,gy,gz`). It normalizes
the timestamp to seconds since the first sample, prints each row as it
arrives, and on `Ctrl+C` saves everything collected so far to `imu_data.csv`.

## Running

```
pip install -r requirements.txt
python src/imu_serial_logger.py
```

The serial port is currently hardcoded to `COM3` — change the `serial.Serial(...)`
call at the top of the script if your device enumerates on a different port.

## Structure
- `src/imu_serial_logger.py` — the logger script
