import os
import json

from bmtk.simulator.core.simulation_config import SimulationConfig
from bmtk.simulator.filternet.io_tools import io


class Config(SimulationConfig):
    @property
    def io(self):
        pass

    @property
    def jitter(self):
        pass
