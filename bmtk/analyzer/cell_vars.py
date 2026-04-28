import os
import matplotlib.pyplot as plt

from .io_tools import load_config
from .utils import listify
# from bmtk.utils.cell_vars import CellVarsFile
from bmtk.utils.sonata.config import SonataConfig as ConfigDict
from bmtk.utils.reports import CompartmentReport

# In the case reports are missing units, try to guess based on
missing_units = {
    'V_m': 'mV',
    'cai': 'mM',
    'v': 'mV'
}


def _get_cell_report(config_file, report_name):
    pass


def load_reports(config_file):
    """"""
    pass


def plot_report(config_file=None, report_file=None, report_name=None, variables=None, node_ids=None):
    pass



