from termcolor import cprint


class Analysis:

    def __init__(self):
        self.vm = [10, 20, 30, 40]

        self.methods = ["PS0", "COA", "SSA", "WOA", "IGWO", "HHO", "PDO", "Hybrid"]

    def Simulation_Analysis(self):
        results_all = {}
