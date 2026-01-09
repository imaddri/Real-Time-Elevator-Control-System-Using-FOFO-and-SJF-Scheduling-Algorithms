# Elevator Control System 🛗

An intelligent simulation system for elevator control using different scheduling algorithms to improve service efficiency and reduce waiting time.

![Project Image](Real-Time%20Elevator%20Control%20System%20Using%20FOFO.png)

---

## 📋 Overview

This project provides a comprehensive simulation of modern elevator systems using two different algorithms:

1. **FIFO (First In First Out)** - Processes requests in the order they are received
2. **SJF (Shortest Job First)** - Processes requests based on the closest floor to the elevator's current position

---

## 🏗️ Project Structure

```
Elevator Control/
├── FIFO/
│   ├── FIFO.py                        # FIFO Algorithm Implementation
│   ├── elevator FIFO.html             # Web Interface for FIFO Simulation
│   └── simulation_FIFO_output.md      # FIFO Simulation Results
├── SJF/
│   ├── SJF (2).py                     # SJF Algorithm Implementation
│   └── simulation_SJF_output.md       # SJF Simulation Results
└── README.md                          # This File
```

---

## ✨ Key Features

### 1️⃣ FIFO System
- **Logic**: Processes requests in the order they are received
- **Use Case**: Suitable for simple systems
- **Number of Floors**: 5 floors (0 to 4)
- **Characteristics**:
  - Automatic door opening and closing
  - Pickup of additional passengers on the way
  - Sequential request processing

### 2️⃣ SJF System
- **Logic**: Processes the closest request to the current position first
- **Use Case**: Suitable for advanced systems requiring high efficiency
- **Number of Floors**: 10 floors (0 to 9)
- **Characteristics**:
  - Dynamic selection of closest destination
  - Reduces travel time consumption
  - Concurrent processing of multiple requests

---

## 🚀 Quick Start

### Requirements
- Python 3.6+
- `collections` library (built-in with Python)

### Installation and Execution

#### Running FIFO System:
```bash
cd FIFO
python FIFO.py
```

#### Running SJF System:
```bash
cd SJF
python "SJF (2).py"
```

---

## 📖 User Guide

### User Interface

When the system starts, you will see:
```
Elevator Control System
------------------------
Elevator is currently at floor 0.
Enter the floor numbers to request (0-X, separated by spaces) or -1 to exit:
```

### Usage Steps:

1. **Enter Request**: Input desired floor numbers separated by spaces
   ```
   4 3 1
   ```

2. **Set Destination**: When the elevator arrives, specify your destination floor
   ```
   You are at floor 4. Enter your destination floor (0-9):
   ```

3. **Exit**: Enter `-1` to exit the program
   ```
   -1
   ```

---

## 🔧 Technical Details

### Key Variables

| Variable | Type | Description |
|----------|------|-------------|
| `FLOORS` | int | Number of floors in the building |
| `current_floor` | int | Current floor of the elevator |
| `floor_requests` | deque | Queue of floor requests |
| `door_state` | bool | State of elevator doors |
| `direction` | int | Direction of elevator movement |

### Main Functions

#### 1. `open_doors()`
Opens the elevator doors and displays a waiting message
```python
def open_doors():
    print(f"Doors opening at floor {current_floor}...")
    time.sleep(2)
```

#### 2. `close_doors()`
Closes the elevator doors
```python
def close_doors():
    print("Doors closing...")
    time.sleep(2)
```

#### 3. `move_elevator(target_floor)`
Moves the elevator to the target floor
```python
def move_elevator(target_floor):
    # Movement and direction logic
```

#### 4. `process_requests()`
Processes all passenger requests according to the selected algorithm

---

## 📊 Simulation Results

### FIFO Simulation
- Requests processed in order: 4 → 3
- Total Time: ~8 seconds
- Additional passengers picked up automatically

**Conclusion**: Simple system but may be less efficient in complex systems

### SJF Simulation
- Closest floor selected first
- Total Time: ~6 seconds
- Better distribution of requests

**Conclusion**: More efficient system reducing wait time

---

## 🔍 Algorithm Comparison

| Criterion | FIFO | SJF |
|-----------|------|-----|
| Efficiency | Medium | High |
| Complexity | Simple | Medium |
| Number of Floors | 5 | 10 |
| Response Time | Slower | Faster |
| Fairness | Fair | May be unfair |

---

## 🎯 Use Cases

### ✅ When to Use FIFO?
- Simple systems with low traffic
- When fairness is a priority
- Few fluctuations in request numbers

### ✅ When to Use SJF?
- Complex systems with high traffic
- When minimizing wait time is priority
- High-rise buildings and large structures

---

## 🐛 Error Handling

The system includes comprehensive error handling:

```python
try:
    destination = int(input("..."))
    if 0 <= destination < FLOORS:
        # Process request
    else:
        print("Invalid floor. Please try again.")
except ValueError:
    print("Invalid input. Please enter a valid floor number.")
```

---

## 📝 Important Notes

1. **The simulation includes time delays** to mimic reality:
   - 1 second for each movement between floors
   - 2 seconds for door opening/closing

2. **Requests are processed dynamically** - New requests can be added during execution

3. **Pickup of additional passengers** - If the elevator passes a requested floor, it will stop to pick them up

---

## 🔮 Future Improvements

- [ ] Add enhanced GUI interface
- [ ] Support different request priorities (emergency cases)
- [ ] SCAN and C-SCAN algorithms
- [ ] Detailed performance statistics
- [ ] Multiple elevator simulation
- [ ] Database for logging and statistics

---

## 📚 References and Resources

- [Process Scheduling in Operating Systems](https://en.wikipedia.org/wiki/Scheduling_(computing))
- [Elevator Algorithm](https://en.wikipedia.org/wiki/Elevator_algorithm)
- [Python Collections Documentation](https://docs.python.org/3/library/collections.html)

---

## 👨‍💻 Contributing

This is an educational project. Suggestions and improvements are welcome!

---

## 📄 License

This project is available for free use for educational and personal purposes.

---

## 📞 Support and Contact

If you encounter any issues or have questions, please check the following files:
- `FIFO/simulation_FIFO_output.md` - FIFO Simulation Results
- `SJF/simulation_SJF_output.md` - SJF Simulation Results

---

<div align="center">

**This project was created as part of studying process scheduling algorithms**

⭐ If you find this project helpful, please star it! ⭐

</div>
