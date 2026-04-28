# Copyright 2017. Allen Institute. All rights reserved
#
# Redistribution and use in source and binary forms, with or without modification, are permitted provided that the
# following conditions are met:
#
# 1. Redistributions of source code must retain the above copyright notice, this list of conditions and the following
# disclaimer.
#
# 2. Redistributions in binary form must reproduce the above copyright notice, this list of conditions and the following
# disclaimer in the documentation and/or other materials provided with the distribution.
#
# 3. Neither the name of the copyright holder nor the names of its contributors may be used to endorse or promote
# products derived from this software without specific prior written permission.
#
# THIS SOFTWARE IS PROVIDED BY THE COPYRIGHT HOLDERS AND CONTRIBUTORS "AS IS" AND ANY EXPRESS OR IMPLIED WARRANTIES,
# INCLUDING, BUT NOT LIMITED TO, THE IMPLIED WARRANTIES OF MERCHANTABILITY AND FITNESS FOR A PARTICULAR PURPOSE ARE
# DISCLAIMED. IN NO EVENT SHALL THE COPYRIGHT HOLDER OR CONTRIBUTORS BE LIABLE FOR ANY DIRECT, INDIRECT, INCIDENTAL,
# SPECIAL, EXEMPLARY, OR CONSEQUENTIAL DAMAGES (INCLUDING, BUT NOT LIMITED TO, PROCUREMENT OF SUBSTITUTE GOODS OR
# SERVICES; LOSS OF USE, DATA, OR PROFITS; OR BUSINESS INTERRUPTION) HOWEVER CAUSED AND ON ANY THEORY OF LIABILITY,
# WHETHER IN CONTRACT, STRICT LIABILITY, OR TORT (INCLUDING NEGLIGENCE OR OTHERWISE) ARISING IN ANY WAY OUT OF THE USE
# OF THIS SOFTWARE, EVEN IF ADVISED OF THE POSSIBILITY OF SUCH DAMAGE.
#
import os
import numpy as np
from neuron import h
import inspect
try:
    from sklearn.decomposition import PCA
except Exception as e:
    pass

from bmtk.simulator.bionet.pyfunction_cache import add_cell_model, add_cell_processor
from bmtk.simulator.bionet.io_tools import io
from bmtk.simulator.bionet.nml_reader import NMLTree


"""
Functions for loading NEURON cell objects.

Functions will be loaded by bionetwork and called when a new cell object is created. These are for standard models
loaded with Cell-Types json files or their NeuroML equivelent, but may be overridden by the users.
"""

def loadHOC(cell, template_name, dynamics_params):
    """A Generic function for creating a cell object from a NEURON HOC Template (eg. a \*.hoc file with 
    `begintemplate template_name` in header). It essentially tries to guess the correct parameters that need to be
    called so may not work the majority of the times and require to be overloaded.

    :param cell: A SONATA node object, can be used as a dict to get individual properties of current cell.
    :param template_name: name of HOCTemplate as stored in "model_template" attribute (hoc:<template_name>).
    :param dynamics_params: Dictionary containing contents of cell['dynamics_params'] as loaded from a json file or hdf5. 
        If cell does not have "dynamics_params" attributes then will be set to None.
    """
    pass


def IntFire1(cell, template_name, dynamics_params):
    """Loads a point integrate and fire neuron"""
    pass


def Biophys1(cell, template_name, dynamic_params):
    """Loads a biophysical NEURON hoc object using Cell-Types database objects."""
    morphology_file = cell.morphology_file
    hobj = h.Biophys1(str(morphology_file))
    #fix_axon(hobj)
    #set_params_peri(hobj, dynamic_params)
    return hobj


def Biophys1_nml(json_file):
    # TODO: look at examples to see how to convert .nml files
    raise NotImplementedError()


def Biophys1_dict(cell):
    """ Set parameters for cells from the Allen Cell Types database Prior to setting parameters will replace the
    axon with the stub
    """
    pass


def aibs_perisomatic(hobj, cell, dynamics_params):
    pass


def fix_axon_peri(hobj):
    """Replace reconstructed axon with a stub

    :param hobj: hoc object
    """
    pass


def set_params_peri(hobj, biophys_params):
    """Set biophysical parameters for the cell

    :param hobj: NEURON's cell object
    :param biophys_params: name of json file with biophys params for cell's model which determine spiking behavior
    :return:
    """
    passive = biophys_params['passive'][0]
    conditions = biophys_params['conditions'][0]
    genome = biophys_params['genome']

    # Set passive properties
    cm_dict = dict([(c['section'], c['cm']) for c in passive['cm']])
    for sec in hobj.all:
        sec.Ra = passive['ra']
        sec.cm = cm_dict[sec.name().split(".")[1][:4]]
        sec.insert('pas')

        for seg in sec:
            seg.pas.e = passive["e_pas"]

    # Insert channels and set parameters
    for p in genome:
        sections = [s for s in hobj.all if s.name().split(".")[1][:4] == p["section"]]

        for sec in sections:
            if p["mechanism"] != "":
                sec.insert(p["mechanism"])
            setattr(sec, p["name"], p["value"])

    # Set reversal potentials
    for erev in conditions['erev']:
        sections = [s for s in hobj.all if s.name().split(".")[1][:4] == erev["section"]]
        for sec in sections:
            sec.ena = erev["ena"]
            sec.ek = erev["ek"]


def aibs_allactive(hobj, cell, dynamics_params):
    pass


def fix_axon_allactive(hobj):
    """Replace reconstructed axon with a stub

    Parameters
    ----------
    hobj: instance of a Biophysical template
        NEURON's cell object
    """
    pass


def set_params_allactive(hobj, params_dict):
    # params_dict = json.load(open(params_file_name, 'r'))
    pass


def aibs_perisomatic_directed(hobj, cell, dynamics_params):
    pass


def aibs_allactive_directed(hobj, cell, dynamics_params):
    pass


def fix_axon_perisomatic_directed(hobj):
    # io.log_info('Fixing Axon like perisomatic')
    pass


def fix_axon_allactive_directed(hobj):
    pass


def get_axon_direction(hobj):
    pass


nml_files = {}  # For caching neuroml file trees
def NMLLoad(cell, template_name, dynamic_params):
    """Convert a NEUROML file to a NEURON hoc cell object.

    Current limitations:
    * Ignores nml morphology section. You must pass in a swc file
    * Only for biophysically detailed cell biophysical components. All properties must be assigned to a segment group.

    :param cell:
    :param template_name:
    :param dynamic_params:
    :return:
    """
    pass

def set_extracellular(hobj, cell, dynamics_params):
    pass


add_cell_model(loadHOC, directive='hoc', model_type='biophysical')
add_cell_model(NMLLoad, directive='nml', model_type='biophysical')
add_cell_model(Biophys1, directive='ctdb:Biophys1', model_type='biophysical', overwrite=False)
add_cell_model(Biophys1, directive='ctdb:Biophys1.hoc', model_type='biophysical', overwrite=False)
add_cell_model(IntFire1, directive='nrn:IntFire1', model_type='point_process', overwrite=False)
add_cell_model(IntFire1, directive='nrn:IntFire1', model_type='point_neuron', overwrite=False)


add_cell_processor(aibs_perisomatic, overwrite=False)
add_cell_processor(aibs_allactive, overwrite=False)
add_cell_processor(aibs_perisomatic_directed, overwrite=False)
add_cell_processor(aibs_allactive_directed, overwrite=False)
add_cell_processor(set_extracellular, overwrite=False)
add_cell_processor(set_extracellular, 'extracellular', overwrite=False)
