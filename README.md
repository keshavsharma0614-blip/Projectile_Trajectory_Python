# 🎩 Probability Calculator using Monte Carlo Simulation

## 📌 Overview
This project implements a probability calculator using **Monte Carlo Simulation** to estimate the likelihood of drawing specific combinations of colored balls from a hat. Instead of relying on complex probability formulas, the solution performs a large number of randomized experiments and computes an approximate probability based on successful outcomes.

The project is designed using **Object-Oriented Programming (OOP)** principles in Python and demonstrates the practical application of randomness, simulation, and probability estimation.

---

## 🧠 Problem Statement
Given a hat containing balls of different colors in specified quantities, determine the probability that a random draw of a fixed number of balls will contain **at least a certain number of specific colored balls**.

---

## ⚙️ Methodology (How It Works)
1. A `Hat` object is created to store balls of different colors.
2. Balls are drawn randomly **without replacement**.
3. The experiment is repeated multiple times using deep copies of the hat.
4. Each experiment is checked against the required condition.
5. Probability is calculated using:


This approach ensures accuracy through repeated simulations.

---

## 🛠️ Technologies & Concepts Used
- **Language:** Python  
- **Programming Paradigm:** Object-Oriented Programming  
- **Core Concepts:**
  - Monte Carlo Simulation
  - Random Sampling
  - Probability Estimation
  - Deep Copying Objects
- **Tool:** Visual Studio Code  

---

## 📄 Source Code

```python
"""
Project Name: Probability Calculator using Monte Carlo Simulation

Description:
This program estimates the probability of drawing specific combinations
of colored balls from a hat using Monte Carlo simulation.

Language: Python
Tool: VS Code
"""

import random
import copy

class Hat:
    """
    Represents a hat containing colored balls.
    """
    def __init__(self, **balls):
        self.contents = []
        for color, count in balls.items():
            self.contents.extend([color] * count)

    def draw(self, num_balls):
        """
        Randomly draws balls from the hat without replacement.
        """
        if num_balls >= len(self.contents):
            drawn = self.contents.copy()
            self.contents.clear()
            return drawn

        drawn_balls = []
        for _ in range(num_balls):
            index = random.randrange(len(self.contents))
            drawn_balls.append(self.contents.pop(index))

        return drawn_balls


def experiment(hat, expected_balls, num_balls_drawn, num_experiments):
    """
    Performs Monte Carlo simulation to estimate probability.
    """
    success_count = 0

    for _ in range(num_experiments):
        hat_copy = copy.deepcopy(hat)
        drawn = hat_copy.draw(num_balls_drawn)

        drawn_count = {}
        for ball in drawn:
            drawn_count[ball] = drawn_count.get(ball, 0) + 1

        success = True
        for color, count in expected_balls.items():
            if drawn_count.get(color, 0) < count:
                success = False
                break

        if success:
            success_count += 1

    return success_count / num_experiments
