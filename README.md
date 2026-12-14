# Two-Sensor-Line-Following
Two-Sensor Line-Following Logic

1. Project Title

Two-Sensor Line-Following Logic using Arduino Uno.

2. Problem Being Solved

This project demonstrates how two photoresistor sensors detect a line and control LED indicators to show the direction of a line-following robot.

3. Components Used

- Arduino Uno
- 2 Photoresistor Sensors
- 3 LEDs
- 3 × 220Ω Resistors
- Jumper Wires

4. Pin Mapping

Component| Arduino Pin
Left Sensor AO| A0
Right Sensor AO| A1
Left LED| D8
Forward LED| D9
Right LED| D10
Sensor VCC| 5V
Sensor GND| GND
LED Cathodes| GND

5. Arduino Code

The Arduino code reads both photoresistor sensors and controls the three LED indicators based on the sensor readings.

6. Wokwi Link

(Paste your Wokwi project link here.)

7. Testing Results

The project was tested using two photoresistor sensors. The LEDs indicated left, forward, and right directions depending on the sensor readings.

8. Changes Made After Testing

The sensor threshold was changed from 500 to 600 to adjust the line detection sensitivity.

9. How the System Works

The photoresistor sensors detect changes in light levels. The Arduino processes the sensor readings and activates the appropriate LED to indicate the robot's direction.
