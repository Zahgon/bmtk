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
import h5py
from collections import defaultdict
import pandas as pd
import numpy as np
import six
"""
Most of these functions were collected from previous version of pointnet and are no longer tested and tested. However
some functions may still be used by some people internally at AI for running their own simulations. I have marked all
such functions as UNUSED.

I will leave them alone for now but in the future they should be purged or updated.
"""


def read_LGN_activity(trial_num, file_name):
    # UNUSED.
    pass


def read_conns(file_name):
    # UNUSED.
    pass


def gen_recurrent_csv(num, offset, csv_file):
    # UNUSED.
    pass


def gen_recurrent_h5(num, offset, h5_file):
    # UNUSED.
    pass


def load_params(node_name, model_name):
    """
    load information regarding nodes and cell_models from csv files

    Parameters
    ----------
    node_name: json file name for node information
    model_name: json file name for neuron model information

    Returns
    -------
    node_info: 2d array of node info read out from the json file
    mode_info: 2d array of model info read out from the json file
    dict_coordinates: dictionary of coordinates. keyword is the node_id and entries are the x,y and z coordinates.
    """
    pass


def load_conns(cnn_fn):
    """
    load information regarding connectivity from csv files

    Parameters
    ----------
    cnn_fn: json file name for connection information

    Returns
    -------
    connection dictionary
    """
    pass
