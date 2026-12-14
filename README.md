# Two-Sensor-Line-Following
# Two-Sensor Line-Following Logic

## 1. Project Title
Two-Sensor Line-Following Logic using Arduino Uno.

## 2. Problem Being Solved
This project uses two photoresistor sensors to detect a line and three LED indicators to show the robot's direction.

## 3. Components Used
- Arduino Uno
- 2 Photoresistor Sensors
- 3 LEDs
- 3 × 220Ω Resistors
- Jumper Wires
- Breadboard

## 4. Pin Mapping
| Component | Arduino Pin |
|---|---|
| Left Sensor AO | A0 |
| Right Sensor AO | A1 |
| Left LED | D8 |
| Forward LED | D9 |
| Right LED | D10 |
| Sensor VCC | 5V |
| Sensor GND | GND |
| LED Cathodes | GND |

## 5. Arduino Code
```cpp
// const int LEFT_SENSOR = A0;
const int RIGHT_SENSOR = A1;

const int LEFT_LED = 8;
const int FORWARD_LED = 9;
const int RIGHT_LED = 10;

const int DARK_THRESHOLD = 700;

void setup() {
  pinMode(LEFT_LED, OUTPUT);
  pinMode(FORWARD_LED, OUTPUT);
  pinMode(RIGHT_LED, OUTPUT);

  Serial.begin(9600);
}

void loop() {
  int leftValue = analogRead(LEFT_SENSOR);
  int rightValue = analogRead(RIGHT_SENSOR);

  bool leftDetectsLine = leftValue > DARK_THRESHOLD;
  bool rightDetectsLine = rightValue > DARK_THRESHOLD;

  digitalWrite(LEFT_LED, LOW);
  digitalWrite(FORWARD_LED, LOW);
  digitalWrite(RIGHT_LED, LOW);

  if (leftDetectsLine && rightDetectsLine) {
    // Both sensors detect the line
    digitalWrite(FORWARD_LED, HIGH);
    Serial.println("FORWARD");
  }
  else if (leftDetectsLine && !rightDetectsLine) {
    // Left sensor detects the line
    digitalWrite(LEFT_LED, HIGH);
    Serial.println("STEER LEFT");
  }
  else if (!leftDetectsLine && rightDetectsLine) {
    // Right sensor detects the line
    digitalWrite(RIGHT_LED, HIGH);
    Serial.println("STEER RIGHT");
  }
  else {
    // Neither sensor detects the line
    Serial.println("SEARCH / STOP");
  }

  delay(200);
}

## 6. Wokwi Link

[Click here to view the Wokwi Simulation](https://wokwi.com/projects/483296083680320513)

## 7. Testing Results

The project was tested using two photoresistor sensors and three LED indicators.

- Both sensors detect the line: Forward LED turns ON.
- Left sensor detects the line: Left LED turns ON.
- Right sensor detects the line: Right LED turns ON.
- Neither sensor detects the line: All LEDs remain OFF.

## 8. Changes Made After Testing

The sensor threshold was changed from 500 to 600 to adjust the sensitivity of the line detection system.

The delay was set to 200 milliseconds to allow the Arduino to read the sensor values regularly.

## 9. How the System Works

The two photoresistor sensors detect changes in light levels and send analog readings to the Arduino Uno.

The Arduino compares the sensor readings with the set threshold of 600. Based on the readings, it activates the appropriate LED to indicate the direction:

- Left LED – indicates left.
- Forward LED – indicates forward.
- Right LED – indicates right.

This project demonstrates the basic logic of a two-sensor line-following system.
