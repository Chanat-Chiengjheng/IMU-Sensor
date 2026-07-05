import serial
import pandas as pd

ser = serial.Serial('COM3', 921600)

data = []
start_time = None

print("Collecting data... Press Ctrl+C to stop")

try:
    while True:
        line = ser.readline().decode('utf-8').strip()
        values = line.split(',')

        if len(values) == 7:
            try:
                t, ax, ay, az, gx, gy, gz = map(float, values)

                if start_time is None:
                    start_time = t

                t = (t - start_time) / 1000  # convert ms to seconds

                data.append([t, ax, ay, az, gx, gy, gz])

                print(t, ax, ay, az, gx, gy, gz)

            except ValueError:
                pass

except KeyboardInterrupt:
    print("Stopped!")

df = pd.DataFrame(data, columns=['Time', 'Ax', 'Ay', 'Az', 'Gx', 'Gy', 'Gz'])
df.to_csv('imu_data.csv', index=False)

print("Saved to imu_data.csv")
