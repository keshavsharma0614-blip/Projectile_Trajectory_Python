import random
import copy

class Hat:
    def __init__(self, **balls):
        # Create contents list from keyword arguments
        self.contents = []
        for color, count in balls.items():
            self.contents.extend([color] * count)

    def draw(self, num_balls):
        # If requested balls exceed available balls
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
    success_count = 0

    for _ in range(num_experiments):
        # Make a deep copy of the hat for each experiment
        hat_copy = copy.deepcopy(hat)

        drawn = hat_copy.draw(num_balls_drawn)

        # Count drawn balls
        drawn_count = {}
        for ball in drawn:
            drawn_count[ball] = drawn_count.get(ball, 0) + 1

        # Check if experiment is successful
        success = True
        for color, count in expected_balls.items():
            if drawn_count.get(color, 0) < count:
                success = False
                break

        if success:
            success_count += 1

    # Probability calculation
    return success_count / num_experiments
