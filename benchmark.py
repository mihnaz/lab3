import random
import time

from washing_machine import ERROR, START, TIMER, MealyMachine, MooreMachine

N, REPEATS = 10_000, 200
SEQ = random.Random(42).choices([TIMER, START, ERROR], weights=[70, 28, 2], k=N)


def run_moore():
    m = MooreMachine()
    for e in SEQ:
        m.to_next(e)
        m.get_output()


def run_mealy():
    m = MealyMachine()
    for e in SEQ:
        m.process(e)


def bench(func):
    total = 0.0
    for _ in range(REPEATS):
        start = time.perf_counter()
        func()
        total += time.perf_counter() - start
    return total / REPEATS


moore, mealy = bench(run_moore), bench(run_mealy)

print(f"{'':<5}{'среднее':>10}{'на событие':>14}")
for name, avg in (("Мур", moore), ("Мили", mealy)):
    print(f"{name:<5}{avg * 1e3:7.3f} мс{avg / N * 1e9:9.1f} нс")
