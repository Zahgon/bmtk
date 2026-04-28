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
import math
import warnings
import numpy as np
import pandas as pd
import scipy.interpolate as spinterp
import collections
import h5py
import itertools
import scipy.io as sio
import json
import importlib

"""
Most of these functions are not being used directly by popnet, but may still be used in some other capcity. These have
been marked as depreciated, and should be removed soon.


"""


def get_firing_rate_from_nwb(populations, nwb_file, trial):
    """Calculates firing rates for an external population"""
    pass


def get_firing_rates(populations, spike_trains):
    """Calculates firing rates for an external population"""
    #h5_file = h5py.File(nwb_file, 'r')
    #spike_trains_ds = h5_file['processing'][trial]['spike_train']

    # TODO: look into adding a time window rather than searching for min/max t.
    firing_rates = {}
    for pop in populations:
        spike_counts = []
        spike_min_t = 1.0e30
        spike_max_t = 0.0
        for gid in pop.get_gids():
            spike_times = spike_trains.get_times(gid)
            if spike_times is not None and len(spike_times) > 0:
                tmp_min = min(spike_times)
                spike_min_t = tmp_min if tmp_min < spike_min_t else spike_min_t
                tmp_max = max(spike_times)
                spike_max_t = tmp_max if tmp_max > spike_max_t else spike_max_t
                spike_counts.append(len(spike_times))

        # TODO make sure t_diffs is not null and spike_counts has some values
        firing_rates[pop.pop_id] = 1.0e03 * np.mean(spike_counts) / (spike_max_t - spike_min_t)
    return firing_rates

#############################################
# Depreciated
#############################################
def list_of_dicts_to_dict_of_lists(list_of_dicts, default=None):
    pass


#############################################
# Depreciated
#############################################
class KeyDefaultDict(collections.defaultdict):
    def __missing__(self, key):
        pass


#############################################
# Depreciated
#############################################
def create_firing_rate_server(t, y):

    pass


#############################################
# Depreciated
#############################################
def create_nwb_server_file_path(nwb_file_name, nwb_path):
    pass


#############################################
# Depreciated
#############################################
def get_mesoscale_connectivity_dict():

    # Extract data into a dictionary:
    pass


#############################################
# Depreciated
#############################################
def reorder_columns_in_frame(frame, var):
    pass


#############################################
# Depreciated
#############################################
def population_to_dict_for_dataframe(p):
    
    pass


#############################################
# Depreciated
#############################################
def network_dict_to_target_adjacency_dict(network_dict):
    pass


#############################################
# Depreciated
#############################################
def population_list_to_dataframe(population_list):
    pass


#############################################
# Depreciated
#############################################
def df_to_csv(df, save_file_name, index=False, sep=' ', na_rep='None'):
    pass


#############################################
# Depreciated
#############################################
def population_list_to_csv(population_list, save_file_name):
    pass


#############################################
# Depreciated
#############################################
def create_instance(data_dict):
    '''Helper function to create an object from a dictionary containing:

    "module": The name of the module containing the class
    "class": The name of the class to be used to create the object
    '''
    pass


#############################################
# Depreciated
#############################################
def assert_model_known(model, model_dict):
    """Test if a model in in the model_dict; if not, raise UnknownModelError"""
    pass


#############################################
# Depreciated
#############################################
def create_population_list(node_table, model_table):
    """Create a population list from the node and model pandas tables"""
    pass
