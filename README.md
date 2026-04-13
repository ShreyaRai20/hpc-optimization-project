# HPC Optimization Project: Cache-Friendly Data Structures

## Overview

This project demonstrates an optimization technique used in High-Performance Computing (HPC): **cache-friendly data structures**.

It compares:

- Non-Optimized: Python Dictionary
- Optimized: NumPy Array (Contiguous Memory)

---

## Objective

- Analyze performance bottlenecks in HPC
- Improve memory access efficiency
- Compare optimized vs non-optimized structures
- Measure execution time differences

---

## Project Structure

```

hpc-optimization-project/
│
├── src/
│ ├── non_optimized.py
│ ├── optimized.py
│ └── benchmark.py
│
├── results/
├── screenshots/
├── README.md
├── requirements.txt
└── .gitignore

```

---

## ⚙️ Setup Instructions

### Step 1: Clone Repository

```bash
git clone https://github.com/your-username/hpc-optimization-project.git
cd hpc-optimization-project
```

### Step 2: Install Dependencies

```bash
pip install -r requirements.txt
```

---

## Run the Project

```bash
cd src
python benchmark.py
```

---

## Expected Output

```
Running benchmark for size: 10000
Non-Optimized (Dictionary) Time: 0.015 sec
Optimized (NumPy Array) Time: 0.008 sec
Performance Improvement: ~45%
```

---

## How to Capture Screenshots

### Mac:

Press:

```
Command + Shift + 4
```

### Windows:

Press:

```
Windows + Shift + S
```

Save the screenshot and place it inside the `screenshots/` folder.

---

## Screenshots

### Benchmark Output

![Output Screenshot](screenshots/output1.png)

(Add more screenshots if needed)

---

## Performance Insight

The optimized NumPy-based implementation performs better due to:

- Contiguous memory storage
- Improved cache utilization
- Reduced access latency

---

## Limitations

- Python hides low-level memory control
- Not a full HPC environment
- No parallel processing included

---

## Technologies Used

- Python
- NumPy

---

## Author

Shreya Rai

---

## References

- HPC Performance Bugs Study
- NumPy Documentation
- Computer Architecture Research Papers
