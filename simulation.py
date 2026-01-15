import matplotlib.pyplot as plt
import numpy as np
import time

class FogSimulation:
    def __init__(self, fog_nodes, vms):
        self.fog_nodes = fog_nodes
        self.vms = vms
        self.area = 100

        # Random positions for fog nodes
        self.node_positions = {
            n.node_id: np.random.rand(2) * self.area
            for n in fog_nodes
        }

    def show_base(self):
        plt.figure(figsize=(10, 8))
        plt.xlim(0, self.area)
        plt.ylim(0, self.area)
        plt.title("Fog Computing Simulation")

        # Draw fog nodes
        for nid, pos in self.node_positions.items():
            plt.scatter(pos[0], pos[1], s=300, c='blue')
            plt.text(pos[0]+1, pos[1]+1, f"Fog {nid}", fontsize=9)

    def animate_task(self, task, vm):
        src = np.array([5, 5])  # task source
        dst = self.node_positions[vm.host_node.node_id]

        for t in np.linspace(0, 1, 15):
            p = src + t * (dst - src)
            plt.scatter(p[0], p[1], c='green', s=40)
            plt.pause(0.03)

    def run(self, tasks):
        self.show_base()

        for task in tasks:
            if task.assigned_vm is None:
                continue

            vm = next(v for v in self.vms if v.vm_id == task.assigned_vm)
            self.animate_task(task, vm)

        plt.show()
