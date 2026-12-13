from collections import deque
from typing import List, Dict, Self
from dataclasses import dataclass
from enum import Enum, IntEnum, auto

class Movment(IntEnum):
    LEFT = -1
    RIGHT = 1

@dataclass(frozen=True)
class Transition:
    new_symbol: str
    movment: Movment
    new_state: str

class Table:
    def __init__(self, states:List[str], symbols:List[str], stop:str):
        self.states = states
        self.symbols = symbols
        self.stop = stop
        self.table = dict()

    def set_table(self, table:Dict[(str, str), Transition]) -> Self:
        self.table = table
        return self

    def __getitem__(self, key:(str, str)):
        return self.table[key]

class Machine:
    def __init__(self, table:Dict[(str, str), Transition], base_tape:str, base_state:str):
        self.base_tape = base_tape
        self.base_state = base_state

        self.table = table

        self.tape = dict()
        self.tape[0] = self.base_tape  
        self.pointer = 0

        self.current_state = self.base_state

    def __repr__(self):
        text = f"{self.tape} {self.pointer}"
        return text

    def _get_current_pointed(self):
        try:
            return self.tape[self.pointer]
        except KeyError:
            self.tape[self.pointer] = self.base_tape
            return self.base_tape

    def step(self):
        internal_pair = (self.current_state, self._get_current_pointed())
        transition = self.table[internal_pair]
        match transition:
            case Transition(new_symbol, movment, new_state):
                self.tape[self.pointer] = new_symbol
                self.pointer += movment.value
                self.current_state = new_state
            case _:
                raise Exception("Unreachable")

    def run(self, max_iterations):
        iterations = 0
        while self.current_state != self.table.stop:
            self.step()
            iterations += 1
            if iterations >= max_iterations:
                return (False, iterations)
        return (True, iterations)

table = Table(states=["A", "B"], symbols=["0", "1"], stop="Z").set_table({
    ("A", "0") : Transition("1", Movment.RIGHT, "B"),
    ("A", "1") : Transition("1", Movment.LEFT, "B"),
    ("B", "0") : Transition("1", Movment.LEFT, "A"),
    ("B", "1") : Transition("1", Movment.RIGHT, "Z"),
})
BB2machine = Machine(table=table, base_tape="0", base_state="A")
result = BB2machine.run(10)
match result:
    case (False, n):
        print(f"Budget of {n} is not enough to see this machine terminate !")
        print("Or it doesnt, of course.")
    case (True, n):
        print(f"The running time of this machine is {n} !")