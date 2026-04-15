# 📡 Port Status Monitoring Tool (SDN Project)

## 🔹 Problem Statement

The goal of this project is to design and implement a **Port Status Monitoring Tool** using Software Defined Networking (SDN). The system should monitor switch port status changes, detect port UP/DOWN events, log changes, generate alerts, and display the current status in real-time.

---

## 🔹 Objective

* Detect port status changes (UP/DOWN)
* Log all events with timestamps
* Generate alerts on status changes
* Display port status in real-time
* Demonstrate controller–switch interaction using SDN

---

## 🔹 Technologies Used

* **Mininet** – Network simulation
* **Ryu Controller (Python)** – SDN controller
* **OpenFlow Protocol** – Communication between switch and controller
* **Python** – Implementation

---

## 🔹 Project Structure

```
Port-Monitoring-Tool/
 ├── port_monitor_controller.py   # Ryu controller logic
 ├── topology.py                 # Mininet topology
 ├── monitor_display.py          # Live log display
 ├── port_events.log             # Log file (generated automatically)
 ├── README.md                   # Documentation
 ├── screenshots/                # Output screenshots
```

---

## 🔹 Setup Instructions

### 1. Install Dependencies

```bash
sudo apt update
sudo apt install mininet -y
pip3 install ryu
```

---

### 2. Run the Controller

```bash
python -m ryu.cmd.manager port_monitor_controller.py
```

---

### 3. Run the Topology

```bash
sudo python3 topology.py
```

---

### 4. Run the Monitor Display

```bash
python3 monitor_display.py
```

---

## 🔹 Working Explanation

1. The **Mininet topology** creates a virtual network with one switch and multiple hosts.
2. The **Ryu controller** listens for port status events using OpenFlow.
3. When a port changes state (UP/DOWN), the controller:

   * Detects the event
   * Logs it into `port_events.log`
   * Generates an alert if status changes
4. The **monitor_display script** continuously reads the log file and displays updates in real-time with colored output.

---

## 🔹 Test Cases

### ✅ Test Case 1: Normal Operation

* Command:

```bash
pingall
```

* Expected Result: All hosts can communicate successfully.

---

### ❌ Test Case 2: Port Down

* Command:

```bash
link s1 h1 down
```

* Expected Result:

  * Communication fails for that host
  * Log shows port DOWN
  * Alert generated

---

### 🔁 Test Case 3: Port Up

* Command:

```bash
link s1 h1 up
```

* Expected Result:

  * Communication restored
  * Log shows port UP

---

## 🔹 Sample Output

```
[2026-04-15 10:20:10] Switch 1 | Port 1 | State: DOWN  *** ALERT ***
[2026-04-15 10:21:05] Switch 1 | Port 1 | State: UP
```

---

## 🔹 Key Features

* Real-time monitoring of switch ports
* Event logging with timestamps
* Alert generation on status change
* Simple and clear CLI-based display
* SDN-based centralized control

---

## 🔹 Conclusion

This project demonstrates how SDN can be used to monitor and control network behavior dynamically. The controller-based approach provides flexibility, real-time visibility, and centralized management of network events.

---

## 🔹 Future Enhancements

* Web-based dashboard (GUI)
* Email/SMS alerts
* Integration with databases
* Monitoring multiple switches
* Advanced analytics

---

## 🔹 References

* Mininet Documentation: https://mininet.org/
* Ryu SDN Framework: https://osrg.github.io/ryu/
* OpenFlow Specification

---

