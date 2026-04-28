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
import pandas as pd
import numpy as np

try:
    from distutils.version import LooseVersion
    use_sort_values = LooseVersion(pd.__version__) >= LooseVersion('0.19.0')

except:
    use_sort_values = False


def spikes2dict(spikes_file):
    pass


def spike_files_equal(spikes_txt_1, spikes_txt_2, err=0.0001):
    pass


def get_mean_firing_rates(spike_gids, node_ids, tstop_msec):

    """
    Compute mean firing rate over the duration of the simulation
    
    :param spike_gids: gids of cells which spiked
    :param node_ids: np.array of node_ids

    :return mean_firing_rate: np.array mean firing rates

    """
    pass



def spikes_equal_in_window(spikes1,spikes2,twindow):
    """
    Compare spikes within a time window    
    :param spikes1: dict with "time" and "gid" arrays for raster 1
    :param spikes2: dict with "time" and "gid" arrays for raster 2
    :param twindow: [tstart,tend] time window
    
    :return boolean: True if equal, False if different
    """
    pass

