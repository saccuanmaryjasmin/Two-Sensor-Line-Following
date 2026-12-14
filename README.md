# Two-Sensor-Line-Following
Two-Sensor Line-Following Logic

1. Project Title

Two-Sensor Line-Following Logic using Arduino Uno.

2. Problem Being Solved

This project uses two photoresistor sensors to detect a line and three LED indicators to represent the direction of a line-following robot.

3. Components Used

- Arduino Uno
- 2 Photoresistor Sensors
- 3 LEDs
- 3 × 220Ω Resistors
- Jumper Wires
- Breadboard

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

const int LEFT_SENSOR = A0;
const int RIGHT_SENSOR = A1;

const int LEFT_LED = 8;
const int FORWARD_LED = 9;
const int RIGHT_LED = 10;

int threshold = 600;

void setup() {
  pinMode(LEFT_LED, OUTPUT);
  pinMode(FORWARD_LED, OUTPUT);
  pinMode(RIGHT_LED, OUTPUT);

  Serial.begin(9600);
}

void loop() {
  int leftValue = analogRead(LEFT_SENSOR);
  int rightValue = analogRead(RIGHT_SENSOR);

  bool leftLine = leftValue < threshold;
  bool rightLine = rightValue < threshold;

  digitalWrite(LEFT_LED, LOW);
  digitalWrite(FORWARD_LED, LOW);
  digitalWrite(RIGHT_LED, LOW);

  if (leftLine && rightLine) {
    digitalWrite(FORWARD_LED, HIGH);
  }
  else if (leftLine) {
    digitalWrite(LEFT_LED, HIGH);
  }
  else if (rightLine) {
    digitalWrite(RIGHT_LED, HIGH);
  }

  Serial.print("Left: ");
  Serial.print(leftValue);
  Serial.print(" | Right: ");
  Serial.println(rightValue);

  delay(200);
}

6. Wokwi Link

Paste your Wokwi project link here.

7. Testing Results

The LEDs responded to the readings of the two photoresistor sensors. The left LED indicated left, the right LED indicated right, and the forward LED indicated forward movement.

8. Changes Made After Testing

The sensor threshold was changed from 500 to 600 to adjust the sensitivity of the line detection system.

9. How the System Works

The two photoresistor sensors detect changes in light levels and send analog readings to the Arduino. The Arduino compares the readings with the threshold and activates the appropriate LED based on the sensor conditions.
